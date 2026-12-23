/**
 * @param {string} s
 * @return {number}
 */
var appealSum = function (s) {
  const last = {};
  let current = 0;
  let total = 0;

  for (let i = 0; i < s.length; i++) {
    current += i - (last[s[i]] ?? -1);
    last[s[i]] = i;

    total += current;
  }

  return total;

  //   const cache = {};
  //   const dp = (s, index, output) => {
  //     if (index > s.length) {
  //       return output;
  //     }

  //     let sum = 0;

  //     for (let i = 0; i + index <= s.length; i++) {
  //       const text = s.slice(i, i + index);

  //       if (cache[text]) {
  //         sum += cache[text];
  //       } else {
  //         const appeal = new Set(text).size;

  //         cache[text] = appeal;

  //         sum += appeal;
  //       }
  //     }

  //     return dp(s, index + 1, output + sum);
  //   };

  //   return dp(s, 1, 0);
};

console.log(appealSum("abbca"));
console.log(appealSum("code"));
console.log(
  appealSum(
    "wbffqrcpivfxfqgpsjkiwfxvfeapxxeyibdtbqggjnltvfgacwimvdlfnioczezyxtrwwihqpzuvmwklowbxwvrjlwlqbcgsvfdnznaqzlquqmxekwlgrfrdqkmwhjhdsrlubbvbqleipeqnwtrqslqrdzzqcecwfrtuvtkxiiawllvsxgnumzjfxjsvyirjqzvqcdrwvbueujxbyrgwcamzblqisezxhpdveedzfguatroojlvraicceobtbbmefkunlixmpdkzvxhpdfotivyyzxmcwxfmifdawbodltntdbnlgzatvwmefslpbptycundhwcmurhzrknbtzgeleqkahwlgfefksebeveqjaidlajrumpdpoqnwfjwqjqrkbmwvyshjtdnspbsqcyhnbdalbqcyzotvrikvfzbqmjtuiwyqywuukpduawqjeuwsypszndnmokwlcgiexycbmbqlssgnpkkuogdlucywjlopbzufnznshrvkqiojlcvnadumrakohspzvzukmkojrpkxtjrbwfopckxjysdafzvxdsuoltursfmwobtcewr",
  ),
);
console.log(
  appealSum(
    "jffqgvjzoulfnzaniqpjlriqdogyplgteifddtnhyxbzsbyllsnhopualudvdohnypwqapuujyccjktycjccbuiglvruccoyiawjcdjlumthwyirlrxumhkfikmqrjalidgfgfmhhwxrrepqnsjlqreanvnjjdocjlajajboiyplbsvnpvwvehihenpgkypovxjoouwrqkyutkfyralbamjhjsidljspemqiytgiofaeyngztqmdpredrulhepqwrryugsvrqnuywsokyykrjdpgkftgfyroooemyvqbpfaepyhsbilmepjczjczzddasqrvlkdagotixfunwogdlhftcnnrozdjgrezgcipmuzkhinzzvtqfrpksicvlgbiozeyvgsapaxqljyyocwmoystvigczzpecyjoqqejqfnvggstaqyjtsjuvezqmzthcfynvtxwrzegkssnvnibaojbllexjzxzmepfgqpgvjgkrruwengonivmgwrauilfxdjsnywuaycnwowvykdelufbkhuxclepfelnpmkhaesvbmfrsmfbogrqyxpagglxmippfabeyilkrijzxgusblkjjjgnpzdmaoulprqleeturrpolxuxkuaxfnrhubbsqpmeecwofxfnbhhxvzoftnqsfgtlivcmufmwmwqltmhvuggflllnoniamidilprrqqprnsbjfnvdktcsulipffcxamjxtlsecoyraqexzstmdgeaytxgvzfmwcvztabkejssrqivkimgyphcaloejqfiqymfwwrhguuqgxdmqvrydjzzjwqocirukytgvgdshlcqmjtzfrektmviwgeejtvrddocgwdfliuxnhgulqyphuijxqdppoacpwxojsfbdksordrcvcgvzebnrskhjrcmyahhruopmedynccwhdh",
  ),
);
