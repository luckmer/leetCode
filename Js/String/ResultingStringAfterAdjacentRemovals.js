const isConsecutive = (a, b) => {
  if (!a || !b) {
    return false;
  }
  const diff = Math.abs(a.charCodeAt(0) - b.charCodeAt(0));
  return diff === 1 || diff === 25;
};

const resultingString = (s) => {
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
