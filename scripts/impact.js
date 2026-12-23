// impact.js - dependencies with an honest status
function impactOf(ciSysId) {
    var deps = [];
    var r = new GlideRecord('cmdb_rel_ci');
    r.addQuery('child', ciSysId);
    r.setLimit(200);
    r.query();
    while (r.next()) {
        deps.push(r.parent.getDisplayValue());
    }
    var ci = new GlideRecord('cmdb_ci');
    var seen = ci.get(ciSysId) ? ci.getValue('last_discovered') : null;
    return {
        dependents: deps,
        complete: false,
        note: deps.length ? 'recorded dependents only' :
              'no recorded dependents; this is not evidence of no impact',
        lastDiscovered: seen
    };
}
gs.info(JSON.stringify(impactOf('PUT_SYS_ID_HERE')));
