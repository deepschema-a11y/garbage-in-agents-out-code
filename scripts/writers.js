// writers.js - who changed server records in the last 30 days
var g = new GlideAggregate('cmdb_ci_server');
g.addQuery('sys_updated_on', '>', gs.daysAgoStart(30));
g.addAggregate('COUNT');
g.groupBy('sys_updated_by');
g.orderByAggregate('COUNT');
g.query();
while (g.next()) {
    gs.info(g.getValue('sys_updated_by') + ': ' + g.getAggregate('COUNT'));
}
