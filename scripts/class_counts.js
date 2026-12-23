// class_counts.js - background script: CIs per class, largest first
var g = new GlideAggregate('cmdb_ci');
g.addAggregate('COUNT');
g.groupBy('sys_class_name');
g.orderByAggregate('COUNT');
g.query();
while (g.next()) {
    gs.info(g.getValue('sys_class_name') + ': ' + g.getAggregate('COUNT'));
}
