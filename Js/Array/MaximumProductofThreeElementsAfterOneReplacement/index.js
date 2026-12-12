/**
 * @param {number[]} nums
 * @return {number}
 */
const maxProduct = (nums) => {
  const maxPow = 10 ** 5;

  const absolute = nums.map((val) => Math.abs(val));
  const [a, b] = absolute.sort((a, b) => b - a);

  return a * b * maxPow;
};

console.log(maxProduct([-5, 7, 0]));
console.log(maxProduct([-4, -2, -1, -3]));
console.log(maxProduct([0, 10, 0]));
