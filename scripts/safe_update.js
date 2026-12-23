// safe_update.js - WRITES DATA. Dry run by default; test on a clone first.
var DRY_RUN = true;
var LIMIT = 50;
var g = new GlideRecord('cmdb_ci_server');
g.addEncodedQuery('operational_status=1^environmentISEMPTY^nameSTARTSWITHtst-');
g.setLimit(LIMIT);
g.query();
while (g.next()) {
    gs.info((DRY_RUN ? 'would set ' : 'setting ') + g.getValue('name') +
            ' environment from "' + g.getValue('environment') + '" to Test');
    if (!DRY_RUN) {
        g.setValue('environment', 'Test');
        g.update();
    }
}
