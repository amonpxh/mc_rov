import { Component, useEffect, useRef, useState } from "@odoo/owl";
import { Dropdown } from "@web/core/dropdown/dropdown";
import { _t } from "@web/core/l10n/translation";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { standardFieldProps } from "@web/views/fields/standard_field_props";
import { SelectionField, selectionField } from "@web/views/fields/selection/selection_field";

function formatClock(value) {
    const seconds = Math.max(0, Math.floor(value));
    return [Math.floor(seconds / 3600), Math.floor(seconds / 60) % 60, seconds % 60]
        .map((part) => String(part).padStart(2, "0")).join(":");
}

function useSampleAge(getSample, isRunning) {
    const clock = useState({ age: 0, sample: null });
    useEffect((sample, running) => {
        clock.age = 0;
        clock.sample = sample;
        if (running) {
            // Sumar el tiempo transcurrido desde la lectura del servidor, sin usar la hora local.
            const receivedAt = performance.now();
            const timer = setInterval(() => {
                clock.age = Math.floor((performance.now() - receivedAt) / 1000);
            }, 250);
            return () => clearInterval(timer);
        }
    }, () => [getSample(), isRunning()]);
    return () => clock.sample === getSample() ? clock.age : 0;
}

class RepairWorkClock extends Component {
    static template = "mc_rov.RepairWorkClock";
    static props = { ...standardFieldProps };

    setup() {
        this.sampleAge = useSampleAge(() => this.metrics, () => Boolean(this.startedAt));
    }

    get startedAt() {
        return this.props.record.data[this.props.name];
    }

    get metrics() {
        return this.props.record.data.mc_clock_metrics;
    }

    get elapsed() {
        return formatClock(
            (this.metrics?.my_seconds || 0) + (this.startedAt ? this.sampleAge() : 0)
        );
    }
}

class RepairOrderClock extends Component {
    static template = "mc_rov.RepairOrderClock";
    static props = { ...standardFieldProps };
    static components = { Dropdown };

    setup() {
        this.root = useRef("clock");
        this.selection = useState({ id: null, busy: false });
        this.orm = useService("orm");
        this.action = useService("action");
        this.sampleAge = useSampleAge(() => this.summary, () => Boolean(this.summary?.active_count));
    }

    get summary() {
        return this.props.record.data[this.props.name];
    }

    get tasks() {
        return this.summary?.tasks || [];
    }

    get task() {
        return this.tasks.find((task) => task.running)
            || this.tasks.find((task) => task.id === this.selection.id)
            || this.tasks[0];
    }

    get taskTime() {
        return formatClock(this.task.task_seconds + this.task.active_count * this.sampleAge());
    }

    get personalTime() {
        return formatClock(this.task.seconds + (this.task.running ? this.sampleAge() : 0));
    }

    get totalTime() {
        return formatClock(
            (this.summary?.total_seconds || 0) + (this.summary?.active_count || 0) * this.sampleAge()
        );
    }

    get workChoices() {
        const items = this.tasks.map((task) => ({
            label: task.name,
            class: { active: task.id === this.task.id },
            onSelected: () => {
                if (!this.task.running && !this.selection.busy) {
                    this.selection.id = task.id;
                }
            },
        }));
        if (this.props.record.data.state === "under_repair") {
            items.push({ label: _t("Agregar trabajo"), onSelected: () => this.openWorkTab() });
        }
        return items;
    }

    openWorkTab() {
        const tab = this.root.el?.closest(".o_form_sheet")
            ?.querySelector('.o_notebook_headers [role="tab"][name="trabajos_realizados"]');
        if (tab) {
            tab.click();
            tab.scrollIntoView({ block: "nearest" });
        }
    }

    async run(method) {
        const task = this.task;
        const record = this.props.record;
        this.selection.id = task.id;
        this.selection.busy = true;
        try {
            if (await record.isDirty() && !(await record.save())) {
                return;
            }
            const result = await this.orm.call("mc.rov.linea.falla", method, [[task.id]], {
                context: record.context,
            });
            if (result?.type) {
                await this.action.doAction(result, { onClose: () => record.load() });
            } else {
                await record.load();
            }
        } finally {
            this.selection.busy = false;
        }
    }
}

registry.category("fields").add("mc_repair_work_clock", {
    component: RepairWorkClock,
    supportedTypes: ["datetime"],
});

registry.category("fields").add("mc_repair_order_clock", {
    component: RepairOrderClock,
    supportedTypes: ["json"],
});

class RepairWorkSegmentField extends SelectionField {
    get options() {
        return this.props.record.data.item_options || [];
    }

    get string() {
        return this.options.find(([value]) => value === this.value)?.[1] || "";
    }

    onChange(value) {
        return this.props.record.update({ [this.props.name]: value ?? false });
    }
}

registry.category("fields").add("mc_repair_work_segment", {
    ...selectionField,
    component: RepairWorkSegmentField,
    supportedTypes: ["char"],
});
