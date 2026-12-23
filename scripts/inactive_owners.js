// inactive_owners.js - operational CIs owned by inactive users
var g = new GlideRecord('cmdb_ci');
g.addQuery('operational_status', '1');
g.addQuery('owned_by.active', false);
g.setLimit(300);
g.query();
gs.info('found (capped at 300): ' + g.getRowCount());
while (g.next()) {
    gs.info(g.getDisplayValue() + ' | ' + g.getDisplayValue('owned_by'));
}
