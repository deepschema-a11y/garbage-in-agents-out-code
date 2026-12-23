// secrets_scan.js - CI descriptions that look like they contain credentials
var g = new GlideRecord('cmdb_ci');
var q = g.addQuery('short_description', 'CONTAINS', 'password');
q.addOrCondition('comments', 'CONTAINS', 'password');
q.addOrCondition('comments', 'CONTAINS', 'pwd=');
g.setLimit(200);
g.query();
while (g.next()) {
    gs.info(g.getValue('sys_class_name') + ' ' + g.getUniqueValue());
}
