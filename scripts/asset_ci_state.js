// asset_ci_state.js - hardware assets marked retired whose CI is still operational
var g = new GlideRecord('alm_hardware');
g.addQuery('install_status', '7');
g.addNotNullQuery('ci');
g.addQuery('ci.operational_status', '1');
g.setLimit(200);
g.query();
while (g.next()) {
    gs.info(g.getValue('asset_tag') + ' | ' + g.getDisplayValue('ci'));
}
