/**
 * @param {string[]} arr
 * @param {number} k
 * @return {string}
 */
var kthDistinct = (arr, k) => {
  const response = [];

  const set = new Set();

  for (let i = 0; i < arr.length; i++) {
    const bulb = arr[i];

    if (set.has(bulb)) {
      const i = response.indexOf(bulb);
      if (i !== -1) {
        response.splice(i, 1);
      }
    } else {
      set.add(bulb);
      response.push(bulb);
    }
  }

  return response[k - 1] ?? "";
};
