/**
 * @param {number[][]} edges
 * @return {number}
 */
var findCenter = (edges) => {
  const obj = {};

  edges.flat().forEach((el) => {
    obj[el] = (obj[el] | 0) + 1;
  });

  const maxKey = Object.entries(obj).reduce((a, b) => (b[1] > a[1] ? b : a))[0];
  return +maxKey;
};
