// Run the original test file unchanged with an explicit CommonJS VM context.
// This avoids the host's automatic .js module classification.
const fs=require('node:fs');const vm=require('node:vm');const path=require('node:path');
const root='C:/Users/harsh/Downloads/Blue Book 01/blue-book-01/expanded-comparison-2026-12-03';
const context={module:{exports:{}},console};vm.createContext(context);
vm.runInContext(fs.readFileSync(path.join(root,'calculator.js'),'utf8'),context,{filename:'calculator.js'});
const testContext={console,require:(name)=>name==='./calculator.js'?context.module.exports:require(name)};
vm.runInNewContext(fs.readFileSync(path.join(root,'test_calculator.cjs'),'utf8'),testContext,{filename:'test_calculator.cjs'});
