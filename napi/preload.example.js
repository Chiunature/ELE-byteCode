'use strict';

const { contextBridge } = require('electron');
const pikaByteCode = require('./index');

contextBridge.exposeInMainWorld('pikaByteCode', {
  compile: (inputPyPath, outputFilePath) => pikaByteCode.compile(inputPyPath, outputFilePath),
});
