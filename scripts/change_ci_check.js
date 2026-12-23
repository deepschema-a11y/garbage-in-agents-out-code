// change_ci_check.js - closed changes with no CI in the last 30 days
var g = new GlideAggregate('change_request');
g.addQuery('closed_at', '>', gs.daysAgoStart(30));
g.addNullQuery('cmdb_ci');
g.addAggregate('COUNT');
g.groupBy('assignment_group');
g.orderByAggregate('COUNT');
g.query();
while (g.next()) {
    gs.info(g.getDisplayValue('assignment_group') + ': ' + g.getAggregate('COUNT'));
}
