/**
 * @param {number} n
 * @return {number}
 */
const bulbSwitch = (n) => {
  //  if (n <= 1) {
  //     return n;
  // }

  // const bulbs = new Array(n).fill(false);

  // const dp = (bulbs, n, index) => {
  //     if (index === n) {
  //         return;
  //     }

  //     if (index === 0) {
  //         bulbs.fill(true);
  //     } else {
  //         const step = index + 1;

  //         for (let j = index; j < n; j += step) {
  //             bulbs[j] = !bulbs[j];
  //         }
  //     }

  //     dp(bulbs, n, index + 1);
  // };

  // dp(bulbs, n, 0);

  // return bulbs.filter(Boolean).length;

  return Math.floor(Math.sqrt(n));
};

console.log(bulbSwitch(3));
console.log(bulbSwitch(0));
console.log(bulbSwitch(1));
