'use strict';

const path = require('path');

const addonPath = path.join(__dirname, 'build', 'Release', 'pika_bytecode_gen.node');
const addon = require(addonPath);

function compile(inputPyPath, outputFilePath) {
  return addon.compile(inputPyPath, outputFilePath);
}

module.exports = {
  compile,
};
