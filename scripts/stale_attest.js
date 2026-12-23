// stale_attest.js - in-scope applications with no recent update by a person
var limit = gs.daysAgoStart(180);
var g = new GlideRecord('cmdb_ci_appl');
g.addQuery('operational_status', '1');
g.addQuery('sys_updated_on', '<', limit);
g.setLimit(200);
g.query();
while (g.next()) {
    gs.info(g.getValue('name') + ' | owner: ' + g.getDisplayValue('owned_by'));
}
