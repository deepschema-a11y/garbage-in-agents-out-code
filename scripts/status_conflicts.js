// status_conflicts.js - retired by one field, operational by another
var g = new GlideRecord('cmdb_ci');
g.addQuery('operational_status', '1');        // operational
g.addQuery('install_status', '7');            // retired
g.setLimit(500);
g.query();
gs.info('contradictions found: ' + g.getRowCount());
while (g.next()) {
    gs.info(g.getValue('sys_class_name') + ' ' + g.getDisplayValue());
}
