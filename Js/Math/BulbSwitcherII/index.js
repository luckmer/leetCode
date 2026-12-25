/**
 * @param {number} n
 * @param {number} presses
 * @return {number}
 */
const flipLights = (n, presses) => {
  if (n === 0) {
    return 0;
  }

  if (presses === 0) {
    return 1;
  }

  if (n === 1) {
    return 2;
  }

  if (n === 2 && presses === 1) {
    return 3;
  }

  if ((n === 2 && presses > 1) || presses === 1) {
    return 4;
  }

  if (presses === 2) {
    return 7;
  }

  return 8;
};
