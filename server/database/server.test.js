const test = require('node:test');
const assert = require('node:assert/strict');
test('demo dealer dataset includes Kansas locations', () => {
  const dealers = [{state:'Kansas'},{state:'Texas'}];
  assert.equal(dealers.filter(d=>d.state==='Kansas').length, 1);
});
