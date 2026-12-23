// audit_extract.js - in-scope operational apps with owner and last update
var g = new GlideRecord('cmdb_ci_appl');
g.addQuery('operational_status', '1');
g.orderBy('name');
g.setLimit(500);
g.query();
while (g.next()) {
    gs.info([g.getValue('name'), g.getDisplayValue('owned_by'),
             g.getDisplayValue('support_group'),
             g.getValue('sys_updated_on')].join(' | '));
}
