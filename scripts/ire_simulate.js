// ire_simulate.js - ask IRE what it would do, without writing
var payload = {
    items: [{
        className: 'cmdb_ci_linux_server',
        values: { name: 'app-test-01', serial_number: 'SN-TEST-001' }
    }]
};
var result = sn_cmdb.IdentificationEngine.identifyCI(JSON.stringify(payload));
gs.info(result);
