const assert=require('node:assert/strict'),fs=require('node:fs');
const nodes={},document={getElementById:id=>nodes[id]??={value:2,style:{}}};
const js=fs.readFileSync('SeatLab.html','utf8').split('<script>')[1].split('</script>')[0];
eval(js+`
const lines=fs.readFileSync('layouts.csv','utf8').trim().split(/\\r?\\n/).slice(1);
assert.equal(lines.length,500);
assert.deepEqual(original,lines[1].split(',').slice(1,11));
assert.equal($('count').textContent,10);
$('compact').onclick();assert.equal($('count').textContent,20);
$('shuffle').onclick();assert.equal($('sold').textContent,60);
for(const line of lines){
 const parts=line.split(',');
 for(let k=2;k<=4;k++)assert.equal(analyze(parts.slice(1,11),k).groups,+parts[9+k]);
}
console.log('1500 cross-checks passed');
`);
