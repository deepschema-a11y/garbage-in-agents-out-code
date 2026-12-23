// field_fill.js - background script: how often key server fields are filled
var fields = ['support_group', 'owned_by', 'environment', 'operational_status',
              'serial_number', 'last_discovered'];
var total = new GlideAggregate('cmdb_ci_server');
total.addAggregate('COUNT');
total.query();
var all = total.next() ? parseInt(total.getAggregate('COUNT'), 10) : 0;
fields.forEach(function (f) {
    var g = new GlideAggregate('cmdb_ci_server');
    g.addNotNullQuery(f);
    g.addAggregate('COUNT');
    g.query();
    var n = g.next() ? parseInt(g.getAggregate('COUNT'), 10) : 0;
    gs.info(f + ': ' + n + ' of ' + all);
});
