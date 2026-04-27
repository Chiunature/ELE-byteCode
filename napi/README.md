# pika-bytecode-gen N-API

为 `pikaByteCodeGen` 提供 Node/Electron 可调用的 N-API 原生模块。

## 1. 构建

```bash
cd napi
npm install
npm run build
```

构建完成后产物在：

- `napi/build/Release/pika_bytecode_gen.node`

## 2. Node 调用

```js
const pika = require('./napi');
const res = pika.compile('C:/path/main.py', 'C:/path/main.py.o');
console.log('compile result:', res);
```

返回值 `0` 一般表示成功（即 `PIKA_RES_OK`）。

## 3. Electron preload 调用

可参考 `preload.example.js`：

```js
// preload.js
const { contextBridge } = require('electron');
const pikaByteCode = require('./napi');

contextBridge.exposeInMainWorld('pikaByteCode', {
  compile: (inputPyPath, outputFilePath) => pikaByteCode.compile(inputPyPath, outputFilePath),
});
```

渲染进程：

```js
const res = window.pikaByteCode.compile('C:/path/main.py', 'C:/path/main.py.o');
```

## 4. Electron 版本兼容建议

- 需用 **Electron 自带 Node ABI** 重编译原生模块，建议用 `@electron/rebuild`。
- 打包后若 Electron 升级，需重新 `rebuild` 此模块。
