// dup_serials.js - serial numbers shared by more than one hardware CI
var g = new GlideAggregate('cmdb_ci_hardware');
g.addNotNullQuery('serial_number');
g.addAggregate('COUNT', 'serial_number');
g.groupBy('serial_number');
g.addHaving('COUNT', 'serial_number', '>', '1');
g.query();
while (g.next()) {
    gs.info(g.getValue('serial_number') + ': ' +
            g.getAggregate('COUNT', 'serial_number'));
}
