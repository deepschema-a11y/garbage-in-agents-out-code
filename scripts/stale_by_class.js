// stale_by_class.js - operational CIs not discovered within a class window
var windows = { cmdb_ci_server: 14, cmdb_ci_computer: 45 };
for (var table in windows) {
    var g = new GlideAggregate(table);
    g.addQuery('operational_status', '1');
    g.addQuery('last_discovered', '<', gs.daysAgoStart(windows[table]));
    g.addAggregate('COUNT');
    g.query();
    gs.info(table + ' stale: ' + (g.next() ? g.getAggregate('COUNT') : 0));
}
