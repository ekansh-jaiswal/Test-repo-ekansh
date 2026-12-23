const _ = require("lodash");

function mergeSettings(userInput) {
  return _.merge({}, JSON.parse(userInput));
}

module.exports = mergeSettings;
