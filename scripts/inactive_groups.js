// inactive_groups.js - operational CIs whose support group is inactive
var g = new GlideRecord('cmdb_ci');
g.addQuery('operational_status', '1');
g.addQuery('support_group.active', false);
g.setLimit(300);
g.query();
while (g.next()) {
    gs.info(g.getDisplayValue() + ' | ' + g.getDisplayValue('support_group'));
}
