// env_check.js - names that suggest one environment, field that says another
var hints = { 'prd': 'Production', 'prod': 'Production', 'tst': 'Test', 'dev': 'Development' };
var g = new GlideRecord('cmdb_ci_server');
g.addQuery('operational_status', '1');
g.query();
while (g.next()) {
    var name = g.getValue('name') || '';
    var env = g.getDisplayValue('environment');
    for (var k in hints) {
        if (name.toLowerCase().indexOf(k) > -1 && env !== hints[k]) {
            gs.info(name + ': name suggests ' + hints[k] + ', field is "' + env + '"');
            break;
        }
    }
}
