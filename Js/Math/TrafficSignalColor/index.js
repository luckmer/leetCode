/**
 * @param {number} timer
 * @return {string}
 */
const trafficSignal = (timer) => {
  const isRed = timer >= 30 && timer <= 90;

  if (!timer) {
    return "Green";
  }

  if (timer === 30) {
    return "Orange";
  }

  if (isRed) {
    return "Red";
  }

  return "Invalid";
};
