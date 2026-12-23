// owner_tasks.js - WRITES DATA. Creates at most 20 tasks for ownerless apps.
var DRY_RUN = true;
var g = new GlideRecord('cmdb_ci_appl');
g.addQuery('operational_status', '1');
g.addNullQuery('owned_by');
g.setLimit(20);
g.query();
while (g.next()) {
    if (DRY_RUN) {
        gs.info('would raise task for ' + g.getValue('name'));
        continue;
    }
    var t = new GlideRecord('task');
    t.initialize();
    t.setValue('short_description', 'Set an owner for ' + g.getValue('name'));
    t.setValue('cmdb_ci', g.getUniqueValue());
    t.insert();
}
