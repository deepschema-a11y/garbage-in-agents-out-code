// trusted_query.js - servers for a support group, with age and a plain flag
function serversFor(groupSysId, maxAgeDays) {
    var out = { records: [], excludedRetired: true };
    var g = new GlideRecord('cmdb_ci_server');
    g.addQuery('support_group', groupSysId);
    g.addQuery('operational_status', '!=', '6');
    g.setLimit(100);
    g.query();
    var cutoff = gs.daysAgo(maxAgeDays);
    while (g.next()) {
        var seen = g.getValue('last_discovered');
        out.records.push({
            name: g.getValue('name'),
            environment: g.getDisplayValue('environment') || 'unknown',
            current: !!seen && seen > cutoff
        });
    }
    out.truncated = out.records.length === 100;
    return out;
}
gs.info(JSON.stringify(serversFor('PUT_SYS_ID_HERE', 14)));
