# Translation review: /hi/reading-paths/

Outside AI review, not peer review. Round 3 of at most 3. Reviewer gpt-6.2-sol (OpenAI), 2026-12-18; brief sha256 `c209af117f51158b572109dba0bb30db01b20031669d24011cc9ac610ceeda96`; translation sha256 `66d7b2075aecec1ea418dff6537e08766877f2c88f98c41b855bf83bd9e4ddf3`; 9437 tokens in, 4276 out; about $0.03.

## Verdict

Only after the fixes below. The translation needs to distinguish rounding patterns from how amounts are displayed, make clear what the aggregate figures may miss, and avoid adding time bounds or exact timing that the English does not state.

## Findings

- **F1** (major, segment 30): “राशियाँ किस तरह गोल संख्याओं में दिखती हैं” makes the observation sound like a matter of how amounts are displayed. The English says the blockchain shows the rounding patterns in the amounts themselves.  
  Proposed fix: ब्लॉकचेन दिखाता है कि दर्ज राशियों में राउंडिंग का क्या पैटर्न है।
- **F2** (critical, segment 41): In “वह इन कुल आँकड़ों में ज़रूरी नहीं कि दिखे,” “वह” reads as referring to the pool. The limitation is that a single pool’s act of holding back space might not be detectable in the aggregate figures.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> यह नहीं दिखा सकता कि पूल कभी जगह रोककर नहीं रखते। अगर कोई एक पूल ऐसा करे, तो ज़रूरी नहीं कि उसका ऐसा करना इन कुल आँकड़ों में दिखे।
- **F3** (critical, segment 50): “2009 से अब तक के 235 दो-सप्ताह के दौरों” implies that the 235 periods cover the span from 2009 through the present. The English says the study examined 235 two-week periods since 2009 without specifying coverage through the present.  
  Proposed fix: 2009 से आगे की दो-दो हफ़्ते की 235 अवधियों में हमें इस बात का कोई संकेत नहीं मिला कि माइनरों ने ऐसा मिलकर किया: रीसेट से पहले ब्लॉक आने की रफ़्तार में उल्लेखनीय कमी नहीं आई, और दर्ज किए गए समय में बस नाममात्र का खिसकाव दिखा।
- **F4** (critical, segment 51): “हर दो हफ़्ते पर होने वाले” states that the reset occurs on an exact two-week calendar schedule. The English calls it the “two-week difficulty reset” without making that stronger timing claim.  
  Proposed fix: <b>यह इस रास्ते में क्यों है:</b> यह परखता है कि क्या माइनरों ने दो हफ़्ते के चक्र वाले कठिनाई रीसेट में हेराफेरी करने के लिए मिलकर काम किया।
- **F5** (critical, segment 56): In “वह इन कुल आँकड़ों में ज़रूरी नहीं कि दिखे,” “वह” reads as referring to the pool. The English says that the pool’s act of holding back space, not the pool itself, might go undetected in the aggregate figures.  
  Proposed fix: <b>यह क्या नहीं दिखाता:</b> यह नहीं दिखा सकता कि पूल कभी जगह रोककर नहीं रखते। अगर कोई एक पूल ऐसा करे, तो ज़रूरी नहीं कि उसका ऐसा करना इन कुल आँकड़ों में दिखे।

## Could not verify

Nothing listed.
