const { KubuRPCClient, KubuExchangeSDK, KubuPaymentGateway } = require('./src');

const rpc = new KubuRPCClient({ rpcUrl: 'http://127.0.0.1:18332', rpcUser: 'rt', rpcPassword: 'rtpass' });
const sdk = new KubuExchangeSDK(rpc);
const gateway = new KubuPaymentGateway({ sdk, targetNickname: '@merchant', requiredConfirmations: 2 });

gateway.start();
const invoice = await gateway.createInvoice({ amount: '5.25', orderId: 'ORDER-77', returnUrl: 'https://merchant.example/back' });
console.log(invoice.id, invoice.pay_uri, invoice.memo);
