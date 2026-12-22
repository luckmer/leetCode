/**
 * @param {string} s
 * @param {number} k
 * @return {number}
 */
var minDeletion = function(s, k) {
    const collection = new Set(s);

    return [...collection]
        .map(char => s.split(char).length - 1)
        .sort((a, b) => b - a)
        .slice(k).reduce((sum, n) => sum + n, 0);

};

console.log(minDeletion("abc",2))

console.log(minDeletion("aabb",2))

console.log(minDeletion("yyyzz",1))