/**
 * @param {number[]} bulbs
 * @return {number[]}
 */
const toggleLightBulbs = (bulbs) => {
  const response = [];

  const set = new Set();

  for (let i = 0; i < bulbs.length; i++) {
    const bulb = bulbs[i];

    if (set.has(bulb)) {
      const i = response.indexOf(bulb);
      if (i !== -1) {
        set.delete(bulb);
        response.splice(i, 1);
      }
    } else {
      set.add(bulb);
      response.push(bulb);
    }
  }

  return response.sort((a, b) => a - b);
};
