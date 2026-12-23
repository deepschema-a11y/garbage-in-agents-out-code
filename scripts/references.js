// references.js - is anything still pointing at this CI?
var ci = 'PUT_SYS_ID_HERE';
[['task', 'cmdb_ci'], ['task_ci', 'ci_item'], ['cmdb_rel_ci', 'parent'],
 ['cmdb_rel_ci', 'child']].forEach(function (pair) {
    var g = new GlideAggregate(pair[0]);
    g.addQuery(pair[1], ci);
    g.addAggregate('COUNT');
    g.query();
    gs.info(pair[0] + '.' + pair[1] + ': ' + (g.next() ? g.getAggregate('COUNT') : 0));
});
