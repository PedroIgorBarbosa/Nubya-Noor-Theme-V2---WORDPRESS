module.exports = { ci: {
  collect: { url: ['http://localhost:8888/', 'http://localhost:8888/nn-fixture-guide/'], numberOfRuns: 3, settings: {formFactor:'mobile',screenEmulation:{mobile:true,width:375,height:812,deviceScaleFactor:2,disabled:false},chromeFlags:'--no-sandbox'} },
  assert: { assertions: {
    'largest-contentful-paint': ['error', {maxNumericValue:2500}],
    'cumulative-layout-shift': ['error', {maxNumericValue:0.1}],
    'total-blocking-time': ['error', {maxNumericValue:200}]
  } },
  upload: { target: 'filesystem', outputDir: './test-results/lighthouse' }
}};
