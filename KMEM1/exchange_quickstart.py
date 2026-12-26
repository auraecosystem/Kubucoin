import sys
sys.path.insert(0, "/root/Desktop/kubu-exchange-sdk/python")

from kubu_exchange_sdk import KubuRPCClient, KubuExchangeSDK
const { KubuRPCClient, KubuExchangeSDK } = require('./src');
const rpc = new KubuRPCClient({
  rpcUrl: 'http://127.0.0.1:33873',
  rpcUser: 'user',
  rpcPassword: 'pass',
});

const sdk = new KubuExchangeSDK(rpc);
const resolved = await sdk.resolveNickname('@mexc', { requireActive: true });
console.log(resolved.payout_address);

const txid = await sdk.sendToNickname({
  nickname: '@mexc',
  amount: '10.5',
  memo: '12345678',
  memoType: 'numeric',
});
console.log(txid);
