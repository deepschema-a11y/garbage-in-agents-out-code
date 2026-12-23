// orphans.js - operational servers with no relationship at all
var g = new GlideRecord('cmdb_ci_server');
g.addQuery('operational_status', '1');
g.query();
var count = 0;
while (g.next()) {
    var r = new GlideRecord('cmdb_rel_ci');
    var q = r.addQuery('parent', g.getUniqueValue());
    q.addOrCondition('child', g.getUniqueValue());
    r.setLimit(1);
    r.query();
    if (!r.hasNext()) {
        count++;
        if (count <= 100) gs.info(g.getValue('name'));
    }
}
gs.info('servers with no relationship: ' + count);
