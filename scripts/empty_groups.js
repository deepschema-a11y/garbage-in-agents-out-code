// empty_groups.js - active groups with no members
var g = new GlideRecord('sys_user_group');
g.addQuery('active', true);
g.query();
while (g.next()) {
    var m = new GlideAggregate('sys_user_grmember');
    m.addQuery('group', g.getUniqueValue());
    m.addAggregate('COUNT');
    m.query();
    if (!m.next() || parseInt(m.getAggregate('COUNT'), 10) === 0) {
        gs.info(g.getValue('name'));
    }
}
