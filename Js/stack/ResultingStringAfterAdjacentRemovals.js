/**
 * @param {string} s
 * @return {string}
 */

const isConsecutive = (a, b) => {
  if (!a || !b) {
    console.log("break");
    return false;
  }
  const diff = Math.abs(a.charCodeAt(0) - b.charCodeAt(0));
  console.log(diff, a, b);
  return diff === 1 || diff === 25;
};

var resultingString = function (s) {
 
  const stack = [];

  for (const char of s) {
    if (isConsecutive(stack[stack.length - 1], char)) {
      stack.pop();
    } else {
      stack.push(char);
    }
  }

  return stack.join("");
};

console.log(resultingString("adcb")); // ""

