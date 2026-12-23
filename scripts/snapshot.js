// snapshot.js - print current values as JSON before a bulk change
var out = [];
var g = new GlideRecord('cmdb_ci_server');
g.addEncodedQuery('operational_status=1^environmentISEMPTY');
g.setLimit(200);
g.query();
while (g.next()) {
    out.push({ sys_id: g.getUniqueValue(),
               environment: g.getValue('environment') });
}
gs.info(JSON.stringify(out));
