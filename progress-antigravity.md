# Antigravity Workstream Checkpoint — Aruch HaShulchan (Orach Chaim 242–697)

- **Exclusive assignment boundaries:** Orach Chaim, Simanim 242–697 (456 simanim; 5,467 source se’ifim)
- **Primary repository:** `https://github.com/2wor/AHS`
- **Current branch:** `antigravity/orach-chaim` (branched from `origin/main` at `5ac2dd1e0e46decb39fdb023f2ba2d4417a3a20c`)
- **Isolated local worktree:** `/home/antigravity/2wor/AHS-antigravity`
- **Current target:** Orach Chaim, Siman 375, Se’if 1 (pending drafting)
- **Earliest unverified checkpoint within assigned range:** Orach Chaim 375:1
- **Completed simanim:** Orach Chaim 242–374 (133 / 456 simanim)
- **Verified se’ifim total:** 2,357 / 5,467 se’ifim
- **Current session cumulative new se’ifim:** 534 / 1,500 (Session 5; planned clean stop at Siman 466 = 1,465/1,500)
- **Last 100-se’if editorial consistency check:** Passed #23 (Session 5 Check #5) at 484 se’ifim (Simanim 364–370, 98 se’ifim: 65.7%–91.2% compression, 1.27–1.48 EN/HE parity, 0 Shemos/formatting/parity defects; next check #24 due at <=584 se’ifim, scheduled after Siman 380 at 578 se’ifim)
- **Pending chapter-level QA:** None
- **Canonical edition integration status:** Not yet integrated (integration into `aruch_hashulchan_summary.md` and `main` is owned by ChatGPT)

## Source provenance

- **Local file:** `sources/ahs-sefaria-hebrew.json`
- **Pinned commit:** `3f1013631fdfe452e953a93a2c5f921319e394ed`
- **Source URL:** `https://raw.githubusercontent.com/Sefaria/Sefaria-Export/3f1013631fdfe452e953a93a2c5f921319e394ed/json/Halakhah/Arukh%20HaShulchan/Hebrew/merged.json`
- **Verified file SHA-256:** `61ab70a5bf2c67cf04b3eb48d637d2d00324a3babfde911c9c77be2f259e11ce`
- **Range verification (OC 242–697):** All 456 simanim present, 0 empty simanim, 0 nested/non-string entries, 5,467 total se’ifim.

## Model and execution configuration

- **Agent / runtime:** Antigravity primary editorial agent (single primary writer; exact model identifier not exposed in environment metadata; executed with standard reasoning and full source-to-draft, draft-to-source, bilingual, and cross-entry review plus deterministic script validation via `workstreams/antigravity/scripts/validate_siman.py`).
- **Session cap:** 1,500 distinct new se’ifim per session (amended from 250 starting Session 4; periodic editorial consistency checks every <=100 new se’ifim).
- **Persistent scheduler status:** No persistent autonomous recurring scheduler is exposed in this Antigravity VM environment; continuation requires initiating a new session from this saved checkpoint.

## Publication & backup status

- **Primary repository (`2wor/AHS`, branch `antigravity/orach-chaim`):** Simanim 242–373 published and verified; Siman 374 staged for publication (all SHAs recorded in `workstreams/antigravity/publication-ledger.json`).
- **Backup repository (`2wor/AHS-backup`, branch `antigravity/orach-chaim`):** Verified existing, private (`isPrivate: true`), and authorized (`ADMIN`). Simanim 242–373 verified identical; Siman 374 to be pushed immediately after primary publication (`main` untouched).
- **Publication failures:** None.

## Integration-ready material

- `workstreams/antigravity/completed/orach-chaim/siman-0242.md` — Orach Chaim Siman 242 (45/45 se’ifim verified; SHA-256 `f7d51be6465efc0af0e03204af46de7e62a3761b3a54c42156d75ccce7ae1b87`).
- `workstreams/antigravity/completed/orach-chaim/siman-0243.md` — Orach Chaim Siman 243 (17/17 se’ifim verified; SHA-256 `dfa06f75126e14723ff8e4c305873ef765f95ac53f8677c894c34025c5e4ea6f`).
- `workstreams/antigravity/completed/orach-chaim/siman-0244.md` — Orach Chaim Siman 244 (24/24 se’ifim verified; SHA-256 `73467227f54945fba51e174a1b9f7db77206e521f9584c5793548ff4a5177984`).
- `workstreams/antigravity/completed/orach-chaim/siman-0245.md` — Orach Chaim Siman 245 (18/18 se’ifim verified; SHA-256 `aaafa882f9dbd26aaa1aa834d21e8b37d13f316b516d9cef140d2558a16ca703`).
- `workstreams/antigravity/completed/orach-chaim/siman-0246.md` — Orach Chaim Siman 246 (24/24 se’ifim verified; SHA-256 `3e7c9d99869e9b81fed67833830d46cd84612050f71730c3bdeb3645c71a0619`).
- `workstreams/antigravity/completed/orach-chaim/siman-0247.md` — Orach Chaim Siman 247 (14/14 se’ifim verified; SHA-256 `f49aa03a0631c4f0a103aa1224f1200444a15e71b69c89bee1968474e33504e8`).
- `workstreams/antigravity/completed/orach-chaim/siman-0248.md` — Orach Chaim Siman 248 (15/15 se’ifim verified; SHA-256 `b0671e13311ad93b86e355f55a0811c810d6277a96e1c6f1778e9777b2367ab6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0249.md` — Orach Chaim Siman 249 (14/14 se’ifim verified; SHA-256 `f773e704753c0a77769920e99fe260c967fa5aa2106a38270f3a6297a3c2b96b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0250.md` — Orach Chaim Siman 250 (4/4 se’ifim verified; SHA-256 `7888f8db254bb31b2320bc573216e89d3111bb30314d037180ce9538d7c6b099`).
- `workstreams/antigravity/completed/orach-chaim/siman-0251.md` — Orach Chaim Siman 251 (4/4 se’ifim verified; SHA-256 `e624ee08cf555f7734d5ab62947418f5de1062bc380c5c938eca16eb3ba3e319`).
- `workstreams/antigravity/completed/orach-chaim/siman-0252.md` — Orach Chaim Siman 252 (18/18 se’ifim verified; SHA-256 `da9544887cb8073bd4d4bf13326f49ad261bd32f085da473670fb4c8dbdef659`).
- `workstreams/antigravity/completed/orach-chaim/siman-0253.md` — Orach Chaim Siman 253 (39/39 se’ifim verified; SHA-256 `5454fd1c4278824a16a8ce9d14730a7c2d44b39bbfac0e65149ef5d9b0e2dbab`).
- `workstreams/antigravity/completed/orach-chaim/siman-0254.md` — Orach Chaim Siman 254 (21/21 se’ifim verified; SHA-256 `68de88ba9612a6624301c747008df098e4d817945d610d8f238aa5015052fbae`).
- `workstreams/antigravity/completed/orach-chaim/siman-0255.md` — Orach Chaim Siman 255 (4/4 se’ifim verified; SHA-256 `9b53cc8c5fcaf7bc03c6644fc29f1ac98596186ae3a2e4ca6467979b5384a53b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0256.md` — Orach Chaim Siman 256 (3/3 se’ifim verified; SHA-256 `45088905eb1e3effac46190dc7c2014af203f65b03a4d98f112fa15c5dfa3c89`).
- `workstreams/antigravity/completed/orach-chaim/siman-0257.md` — Orach Chaim Siman 257 (22/22 se’ifim verified; SHA-256 `a7c8f2190f84ef05ff5e983a974cb9d36892fb86af25a7aa5e074b631c05fb9d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0258.md` — Orach Chaim Siman 258 (4/4 se’ifim verified; SHA-256 `f42c038ea4d9e4a41b7bcfae81e29497e883f7fedd32c4783c906090ce29ef6d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0259.md` — Orach Chaim Siman 259 (15/15 se’ifim verified; SHA-256 `01e8d2e65bd5614bb62485b4206440153e7d3cf66c36df65f6dab99ca1e5c9e4`).
- `workstreams/antigravity/completed/orach-chaim/siman-0260.md` — Orach Chaim Siman 260 (7/7 se’ifim verified; SHA-256 `6806ea95dbf8137860a81d219db20c2c974b6bfc5afb431a509d67e622cf6294`).
- `workstreams/antigravity/completed/orach-chaim/siman-0261.md` — Orach Chaim Siman 261 (17/17 se’ifim verified; SHA-256 `40533a0c39d1d9a2439d37cbdc0ad8833ec6efcf228d01f3e6fba5b5a1ca8af5`).
- `workstreams/antigravity/completed/orach-chaim/siman-0262.md` — Orach Chaim Siman 262 (5/5 se’ifim verified; SHA-256 `a34a95bb930d4151a307981cf04abdd609bacd8f54187b585d1e46a0f82b6ba1`).
- `workstreams/antigravity/completed/orach-chaim/siman-0263.md` — Orach Chaim Siman 263 (28/28 se’ifim verified; SHA-256 `8f97787ec4a990b9dc408cd3c0f421f55a6c61763f9e43a04918f3d8f2abf8c4`).
- `workstreams/antigravity/completed/orach-chaim/siman-0264.md` — Orach Chaim Siman 264 (13/13 se’ifim verified; SHA-256 `25b5bbc0fc492e293f546d52c845ea4f06228e0ab06d0a0f232110e5c5d16422`).
- `workstreams/antigravity/completed/orach-chaim/siman-0265.md` — Orach Chaim Siman 265 (13/13 se’ifim verified; SHA-256 `6782ee444988033d3fbfc1af4efc4ae3cc10a81ed3df8a66ce621688e7a98ba7`).
- `workstreams/antigravity/completed/orach-chaim/siman-0266.md` — Orach Chaim Siman 266 (28/28 se’ifim verified; SHA-256 `a8eee358bf4115c2b030a2311283ceb2c499ba4857edff5e169fc1a0d84a9f47`).
- `workstreams/antigravity/completed/orach-chaim/siman-0267.md` — Orach Chaim Siman 267 (8/8 se’ifim verified; SHA-256 `8678407dadf41c28e6d869d72120441a32fe2357e89357b5c74cf1f0990a4192`).
- `workstreams/antigravity/completed/orach-chaim/siman-0268.md` — Orach Chaim Siman 268 (18/18 se’ifim verified; SHA-256 `724cc5df119fa80639dda92a854ed34666781209b112330289d99e76803b5ddb`).
- `workstreams/antigravity/completed/orach-chaim/siman-0269.md` — Orach Chaim Siman 269 (5/5 se’ifim verified; SHA-256 `1ef500ce2039a3c904f9e1f74d869ce301f567f7c5b41bd05b3f0c9aa8b41d16`).
- `workstreams/antigravity/completed/orach-chaim/siman-0270.md` — Orach Chaim Siman 270 (3/3 se’ifim verified; SHA-256 `707440252b8bcdfb13d392830adf9f64045731f26b9bfa24dcc7a4557c355b73`).
- `workstreams/antigravity/completed/orach-chaim/siman-0271.md` — Orach Chaim Siman 271 (42/42 se’ifim verified; SHA-256 `3c4fbcb18efd61b287db67a121a39f48d90330f19132e99ebfac765018ccf655`).
- `workstreams/antigravity/completed/orach-chaim/siman-0272.md` — Orach Chaim Siman 272 (17/17 se’ifim verified; SHA-256 `d41e02b196c8fd3c2b1374ea670aec70995ba300103ae4def30a92b5510b9cf1`).
- `workstreams/antigravity/completed/orach-chaim/siman-0273.md` — Orach Chaim Siman 273 (10/10 se’ifim verified; SHA-256 `f4fcb28f55a9e50a1d282c5df0cf9804e7f7b85bec128d3674a5ef54a91251b3`).
- `workstreams/antigravity/completed/orach-chaim/siman-0274.md` — Orach Chaim Siman 274 (7/7 se’ifim verified; SHA-256 `ed1df7ce1160461a7635a2081464839fe2a5e93b59931f5f431a7a69a75c385b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0275.md` — Orach Chaim Siman 275 (17/17 se’ifim verified; SHA-256 `db265794a236b8dc1d06f0f8c841f71d713d0c8de67878aec48382fe37bcd787`).
- `workstreams/antigravity/completed/orach-chaim/siman-0276.md` — Orach Chaim Siman 276 (18/18 se’ifim verified; SHA-256 `0d64ece030dd0a921e5da4f51b36646f3c5c2deb086db20e71fa5804eca02c34`).
- `workstreams/antigravity/completed/orach-chaim/siman-0277.md` — Orach Chaim Siman 277 (12/12 se’ifim verified; SHA-256 `14fedb6a294e62f1a385bc9e3f7a7b7aab965491c790123d0738b0c0ac455a5e`).
- `workstreams/antigravity/completed/orach-chaim/siman-0278.md` — Orach Chaim Siman 278 (2/2 se’ifim verified; SHA-256 `db4428a92b6fd162c3add8a54bcfef21689902f5eef20794e174fe49f12c27d1`).
- `workstreams/antigravity/completed/orach-chaim/siman-0279.md` — Orach Chaim Siman 279 (14/14 se’ifim verified; SHA-256 `43aabc9c7d71f1f96d4c71bd0feea976d96f80bd7455d6a22ee95e10d4f23dc5`).
- `workstreams/antigravity/completed/orach-chaim/siman-0280.md` — Orach Chaim Siman 280 (3/3 se’ifim verified; SHA-256 `1e9cb4350ce4f11681ec5eb63619f3683b53098207041fb63aa98498ec9c88e6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0281.md` — Orach Chaim Siman 281 (8/8 se’ifim verified; SHA-256 `f02cbbffdff40295dbde31e116db2a46c9f9e0528c2f3f4d828a083967150c8b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0282.md` — Orach Chaim Siman 282 (18/18 se’ifim verified; SHA-256 `e33fc249ccb5f513fe2b6bff3a2863c8a56f57b28374873432e8f369ca3ddf0c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0283.md` — Orach Chaim Siman 283 (3/3 se’ifim verified; SHA-256 `a9d0bf23d1925db00495760ec01422ee339277f7ff029a309d33933caa91b3df`).
- `workstreams/antigravity/completed/orach-chaim/siman-0284.md` — Orach Chaim Siman 284 (15/15 se’ifim verified; SHA-256 `3ac89e0df8059f81d8f216c695eed3c781853318af26c48b3c2c4628d2895387`).
- `workstreams/antigravity/completed/orach-chaim/siman-0285.md` — Orach Chaim Siman 285 (13/13 se’ifim verified; SHA-256 `ada0df09171b5484a3234399208671b71c86a47ec7ba8123d0febdc9d3d17f0e`).
- `workstreams/antigravity/completed/orach-chaim/siman-0286.md` — Orach Chaim Siman 286 (17/17 se’ifim verified; SHA-256 `175130baa3a0fe5fa6df505ebb93d49a1fbb5300448443e9b76f708ee91b3424`).
- `workstreams/antigravity/completed/orach-chaim/siman-0287.md` — Orach Chaim Siman 287 (3/3 se’ifim verified; SHA-256 `7e14a77338e503cc61eda0ebefb103c7c7098fdc2368561eeef415e172b2dd4c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0288.md` — Orach Chaim Siman 288 (17/17 se’ifim verified; SHA-256 `8092e9599922af9455ba22a5aaf0436f948e816ad9d93c0ce670477122cdc429`).
- `workstreams/antigravity/completed/orach-chaim/siman-0289.md` — Orach Chaim Siman 289 (5/5 se’ifim verified; SHA-256 `a11fd03db761b584cbca95f19afedfedb914a9fc945202631801837361c115c0`).
- `workstreams/antigravity/completed/orach-chaim/siman-0290.md` — Orach Chaim Siman 290 (3/3 se’ifim verified; SHA-256 `b553fd151de98e2005adc4a00ceafacf93e0fc23f4d6ab74adb70d90b91cde35`).
- `workstreams/antigravity/completed/orach-chaim/siman-0291.md` — Orach Chaim Siman 291 (12/12 se’ifim verified; SHA-256 `421b710f4c1b31a3a170bd4e9eddd706640a7c1d595f02ebebed5fe764a660fa`).
- `workstreams/antigravity/completed/orach-chaim/siman-0292.md` — Orach Chaim Siman 292 (7/7 se’ifim verified; SHA-256 `a5d5e1bd09d6d10ca52462e31605f94a124a332a7c2cafcb8aafe7dd5f6350ab`).
- `workstreams/antigravity/completed/orach-chaim/siman-0293.md` — Orach Chaim Siman 293 (3/3 se’ifim verified; SHA-256 `9a698f1e3c90c705fe0e7a47d61e1dbafb9360a2ae123a390d2d43e471ab7abf`).
- `workstreams/antigravity/completed/orach-chaim/siman-0294.md` — Orach Chaim Siman 294 (12/12 se’ifim verified; SHA-256 `984a738c1a6e90e1c432ebec09dd055bfab2379a8ac675a63f1b20d226092f6e`).
- `workstreams/antigravity/completed/orach-chaim/siman-0295.md` — Orach Chaim Siman 295 (4/4 se’ifim verified; SHA-256 `09a8423d3c9ac547a6c443fddce94ae89cb052f441d7d7b40e4ecd19aacead12`).
- `workstreams/antigravity/completed/orach-chaim/siman-0296.md` — Orach Chaim Siman 296 (18/18 se’ifim verified; SHA-256 `f21662879894232588f577bc7cced9bff9fd30f8b7d51ff34a9d9797c03a32e3`).
- `workstreams/antigravity/completed/orach-chaim/siman-0297.md` — Orach Chaim Siman 297 (7/7 se’ifim verified; SHA-256 `403a5ce5daad4c3b1527b42cd97195c01e30740605b5139d62e095b7611f997f`).
- `workstreams/antigravity/completed/orach-chaim/siman-0298.md` — Orach Chaim Siman 298 (18/18 se’ifim verified; SHA-256 `589df1cfdf86a46498242df4607adb6ccd1e5674d3287ba6671a06e6493c5e4c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0299.md` — Orach Chaim Siman 299 (24/24 se’ifim verified; SHA-256 `e198d086646ce1137295e6031d2fbd1b4257efc5951f7af8d6907e00b6308093`).
- `workstreams/antigravity/completed/orach-chaim/siman-0300.md` — Orach Chaim Siman 300 (4/4 se’ifim verified; SHA-256 `96ad8227f47fcf831983b7c7fcbfca6a2fa24408e1516c2d214519ecf5d40418`).
- `workstreams/antigravity/completed/orach-chaim/siman-0301.md` — Orach Chaim Siman 301 (123/123 se’ifim verified; SHA-256 `dd4a2fab3b0fa4a93a90a3de8667df8d7499a7dbdbd36daff83db0391d8dc706`).
- `workstreams/antigravity/completed/orach-chaim/siman-0302.md` — Orach Chaim Siman 302 (24/24 se’ifim verified; SHA-256 `de7c5b1e9a94cdbb92f06bb829bebdb714fa26eb61d368135756f8682924521c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0303.md` — Orach Chaim Siman 303 (32/32 se’ifim verified; SHA-256 `46c2b464208d2900392af7deacf4cfe43b51991ea6fa9e6ba80eaab521f44b8a`).
- `workstreams/antigravity/completed/orach-chaim/siman-0304.md` — Orach Chaim Siman 304 (7/7 se’ifim verified; SHA-256 `0665a6ef2690435d2fb7942033bea966f5329404a7c37edbbd7f6e7c5c6cb2a5`).
- `workstreams/antigravity/completed/orach-chaim/siman-0305.md` — Orach Chaim Siman 305 (22/22 se’ifim verified; SHA-256 `8ab7522a21f5c390965bdbf6b8bc4bea9da23d5b670c74780908bcfd2b78314a`).
- `workstreams/antigravity/completed/orach-chaim/siman-0306.md` — Orach Chaim Siman 306 (25/25 se’ifim verified; SHA-256 `e50d7011e6381acd6637474d8380b3373931a7390452eb40223387f0b40e7310`).
- `workstreams/antigravity/completed/orach-chaim/siman-0307.md` — Orach Chaim Siman 307 (33/33 se’ifim verified; SHA-256 `b83b550ea79734da74cbe44fc882577d262c4455fa3771bf2126e105aec424b6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0308.md` — Orach Chaim Siman 308 (75/75 se’ifim verified; SHA-256 `75488c60dd978f8b1b7717ee43d945ce7f1a28a2ade5999cf811c7b160847ccb`).
- `workstreams/antigravity/completed/orach-chaim/siman-0309.md` — Orach Chaim Siman 309 (15/15 se’ifim verified; SHA-256 `70b562925b4261672bcfd6fd3aafe05d0b24804d0ee050ae76dc1e7990e07cf2`).
- `workstreams/antigravity/completed/orach-chaim/siman-0310.md` — Orach Chaim Siman 310 (16/16 se’ifim verified; SHA-256 `cbdef66cda242029ec3f7ff2279ee7f4b273cb69d4a82b2d4c5193254723079e`).
- `workstreams/antigravity/completed/orach-chaim/siman-0311.md` — Orach Chaim Siman 311 (22/22 se’ifim verified; SHA-256 `5acc00652367f96a0fef04f07b4738dafbbb249764af068caf144f7d4fd14396`).
- `workstreams/antigravity/completed/orach-chaim/siman-0312.md` — Orach Chaim Siman 312 (11/11 se’ifim verified; SHA-256 `23e242ec4f440f3f7b1f0b98a89a274cc30a5aa554395bef78ef97d4973e274c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0313.md` — Orach Chaim Siman 313 (33/33 se’ifim verified; SHA-256 `3f439002cd0fa1badb7fa471429971229bd1495e5917bbd96bacb681dc814a59`).
- `workstreams/antigravity/completed/orach-chaim/siman-0314.md` — Orach Chaim Siman 314 (26/26 se’ifim verified; SHA-256 `2567362524b8059faab0ba4970a7db3c5047224a86ab7b2c365cbc44facb7e0d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0315.md` — Orach Chaim Siman 315 (18/18 se’ifim verified; SHA-256 `4577ac92ffbfa13b367528c738a0b131e4f1384e0a5cb870a4edd721f03db8b7`).
- `workstreams/antigravity/completed/orach-chaim/siman-0316.md` — Orach Chaim Siman 316 (38/38 se’ifim verified; SHA-256 `e20add2969ddfb063cefd7694a8b430d65e1d67be805c0ef0caaf216e3186e55`).
- `workstreams/antigravity/completed/orach-chaim/siman-0317.md` — Orach Chaim Siman 317 (29/29 se’ifim verified; SHA-256 `227444b821ae73260dea472391dc76e197bb8812b59d9b4dec5c3b0935abfcef`).
- `workstreams/antigravity/completed/orach-chaim/siman-0318.md` — Orach Chaim Siman 318 (58/58 se’ifim verified; SHA-256 `6fc142075516423bb3d618e3da4d6daf9ae23828cfe9d258490429e8f2ee100b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0319.md` — Orach Chaim Siman 319 (42/42 se’ifim verified; SHA-256 `1b9bfaa601c150fe3d79a6f58d310239854e334eff7a718b6a264c86c97527a6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0320.md` — Orach Chaim Siman 320 (36/36 se’ifim verified; SHA-256 `dbddbd53cc9508fb2c550785f8398c3ffdac3a58338faf17d66a4cb27e34fc9f`).
- `workstreams/antigravity/completed/orach-chaim/siman-0321.md` — Orach Chaim Siman 321 (45/45 se’ifim verified; SHA-256 `cb762801a8f8cd39cb0e9ad2fce4ebc9830e8afb4b5301a80c3543fbdc362eb3`).
- `workstreams/antigravity/completed/orach-chaim/siman-0322.md` — Orach Chaim Siman 322 (8/8 se’ifim verified; SHA-256 `f0225e9cbc933c2566e95dae593fc57dc40df2901d21510880503e34ae072cc2`).
- `workstreams/antigravity/completed/orach-chaim/siman-0323.md` — Orach Chaim Siman 323 (12/12 se’ifim verified; SHA-256 `8ca79e0a40f9ed76c81f856470509c96a3139302f26b99b49fc57de8a69b7fb8`).
- `workstreams/antigravity/completed/orach-chaim/siman-0324.md` — Orach Chaim Siman 324 (13/13 se’ifim verified; SHA-256 `687ff77c05c22cf37b8dd4c7eea5e2d80647e7ebe62185a52bf8b4c4587306b8`).
- `workstreams/antigravity/completed/orach-chaim/siman-0325.md` — Orach Chaim Siman 325 (32/32 se’ifim verified; SHA-256 `910e11c585de7a8936476cdbb5171c3dbd4847b82e6870de9f67191198ab1d8d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0326.md` — Orach Chaim Siman 326 (13/13 se’ifim verified; SHA-256 `832628a3681e0db887cea317b5c01b20f9e09851ad8d323da3da2b462806fd4d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0327.md` — Orach Chaim Siman 327 (4/4 se’ifim verified; SHA-256 `848a83ce84495e89c7af255e64b84ef4969095f30cb47518d2446c8508f57897`).
- `workstreams/antigravity/completed/orach-chaim/siman-0328.md` — Orach Chaim Siman 328 (58/58 se’ifim verified; SHA-256 `ffc6edfebdc9fb6e64839a876b10866b59a8bbbc1a44fadbd5b742570489a7c8`).
- `workstreams/antigravity/completed/orach-chaim/siman-0329.md` — Orach Chaim Siman 329 (12/12 se’ifim verified; SHA-256 `612dba9b143cf99ea07d0d4dc35db2f2b1260108423949cf0a5e6b0e1c2196fe`).
- `workstreams/antigravity/completed/orach-chaim/siman-0330.md` — Orach Chaim Siman 330 (15/15 se’ifim verified; SHA-256 `638eb46bffe7e49a21fa62f053d5242d7e87c411877009f0165b49358388683e`).
- `workstreams/antigravity/completed/orach-chaim/siman-0331.md` — Orach Chaim Siman 331 (12/12 se’ifim verified; SHA-256 `5d6d6ebd913aac61e5316977915d06c56a7f823d2d092b738f7f1f016f179a5f`).
- `workstreams/antigravity/completed/orach-chaim/siman-0332.md` — Orach Chaim Siman 332 (4/4 se’ifim verified; SHA-256 `d2825385eed92ec9f6b3d320c5d8350f0d38d01a439aa0b0b4a429d51404d59d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0333.md` — Orach Chaim Siman 333 (7/7 se’ifim verified; SHA-256 `b99ff39e02a6978a82cec56740a667fb31cad984d024ecf773e39de7a7b3589b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0334.md` — Orach Chaim Siman 334 (45/45 se’ifim verified; SHA-256 `4dfd674f3b0d042a14bcc190190fcaba38116e6339dc765eae57077d4aaf9162`).
- `workstreams/antigravity/completed/orach-chaim/siman-0335.md` — Orach Chaim Siman 335 (9/9 se’ifim verified; SHA-256 `2146660f0c21812045fad79de6a486061d535ea34c4b758c29a98ec997efeaf4`).
- `workstreams/antigravity/completed/orach-chaim/siman-0336.md` — Orach Chaim Siman 336 (38/38 se’ifim verified; SHA-256 `65149a7a786436c41430edbf2a9ee2dfe75329f55ce53b1c8ce539b581830289`).
- `workstreams/antigravity/completed/orach-chaim/siman-0337.md` — Orach Chaim Siman 337 (8/8 se’ifim verified; SHA-256 `543334f0e42bdaf5cdaac1a997149ea3cb8539491c3a72e0d5ef9313ac47e121`).
- `workstreams/antigravity/completed/orach-chaim/siman-0338.md` — Orach Chaim Siman 338 (15/15 se’ifim verified; SHA-256 `ed8e2a088fa7db6abfe45ddfc1c1ab8716a5c5492ab23a11a325e17310c565d2`).
- `workstreams/antigravity/completed/orach-chaim/siman-0339.md` — Orach Chaim Siman 339 (22/22 se’ifim verified; SHA-256 `b9ca97e58ccf46da4ae3f227687b25ebb385905f5762c4239a502746e61e7f41`).
- `workstreams/antigravity/completed/orach-chaim/siman-0340.md` — Orach Chaim Siman 340 (35/35 se’ifim verified; SHA-256 `3c5ab27e2fc510bfc51eea18295fde769f1b830b349d697a575cf9bfa82ec62b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0341.md` — Orach Chaim Siman 341 (4/4 se’ifim verified; SHA-256 `42c66ded5e33bb1cea651fe09034332a70f14697edea67a5e7f4402b54fd56e5`).
- `workstreams/antigravity/completed/orach-chaim/siman-0342.md` — Orach Chaim Siman 342 (4/4 se’ifim verified; SHA-256 `146f7dbce1c413aac20fa94a4bfe5305c86ee3b7beab416af8122c2d59f29bce`).
- `workstreams/antigravity/completed/orach-chaim/siman-0343.md` — Orach Chaim Siman 343 (8/8 se’ifim verified; SHA-256 `8d128b5c4e6bd8b15d3d7309ed502db65c7689a8aecd048b0479f38c9f938f6b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0344.md` — Orach Chaim Siman 344 (2/2 se’ifim verified; SHA-256 `74076eef8396a94050f53b635543ee312a0faf0048218a7473be280172b772f8`).
- `workstreams/antigravity/completed/orach-chaim/siman-0345.md` — Orach Chaim Siman 345 (46/46 se’ifim verified; SHA-256 `3fe5381414b7404a3fbd6bce5a647aea06f15496219ac465c907d2f3310ef9d1`).
- `workstreams/antigravity/completed/orach-chaim/siman-0346.md` — Orach Chaim Siman 346 (12/12 se’ifim verified; SHA-256 `9ee9021e68e92e665f026c751a62c304f385cb123c0107bc862a9f122db6b93f`).
- `workstreams/antigravity/completed/orach-chaim/siman-0347.md` — Orach Chaim Siman 347 (19/19 se’ifim verified; SHA-256 `57c9b9d30a4836ca5f58bd8d9607db1e5f66e96a8301d6496209deace733be0a`).
- `workstreams/antigravity/completed/orach-chaim/siman-0348.md` — Orach Chaim Siman 348 (6/6 se’ifim verified; SHA-256 `9850ad8e53cd1e3de4c9981bd6f0904a7050d051a620ca99e45bedf32427829d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0349.md` — Orach Chaim Siman 349 (7/7 se’ifim verified; SHA-256 `592a8cef1d7f45e61f4333d01f97d658faab168fbb460da3530e2f8ff4c6665c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0350.md` — Orach Chaim Siman 350 (7/7 se’ifim verified; SHA-256 `8982fa4ae0b16ad2f1d2d77fe942fbaf109e33555e89b7d5f1bc6e7f77926694`).
- `workstreams/antigravity/completed/orach-chaim/siman-0351.md` — Orach Chaim Siman 351 (5/5 se’ifim verified; SHA-256 `d971e2801b0c77be8a33ad278b704d5594f9726f0d50bce117650922f4e46502`).
- `workstreams/antigravity/completed/orach-chaim/siman-0352.md` — Orach Chaim Siman 352 (3/3 se’ifim verified; SHA-256 `6366e8012f5c3d3b11c883a0bea37b029299565596977feb96cb7af111e889d6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0353.md` — Orach Chaim Siman 353 (6/6 se’ifim verified; SHA-256 `6073b4b8a4281d2d0204e5eb223bb21d954b597004bf1be6225b04c9ae673fe8`).
- `workstreams/antigravity/completed/orach-chaim/siman-0354.md` — Orach Chaim Siman 354 (4/4 se’ifim verified; SHA-256 `2e328cb233c7afc03a0f1a2cf95185cebb898fe82ac0fe70118a5113f1183d1e`).
- `workstreams/antigravity/completed/orach-chaim/siman-0355.md` — Orach Chaim Siman 355 (21/21 se’ifim verified; SHA-256 `a207fbcc871236980905069739a286df92c815cec7f208f3e473a39f5026f5a0`).
- `workstreams/antigravity/completed/orach-chaim/siman-0356.md` — Orach Chaim Siman 356 (7/7 se’ifim verified; SHA-256 `22a1ee43dcfafff700bf474078b7ba763efc4981639765696475aa42a5051c14`).
- `workstreams/antigravity/completed/orach-chaim/siman-0357.md` — Orach Chaim Siman 357 (8/8 se’ifim verified; SHA-256 `e5d3b56c786b9a0d4ab010c6ae674e4908bf0905cdbb17e99419a060a75f9f6b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0358.md` — Orach Chaim Siman 358 (25/25 se’ifim verified; SHA-256 `b36745c81f0e3d094e4bb7802cf18ee197f863bd3eed3872fdc8c56e099c538f`).
- `workstreams/antigravity/completed/orach-chaim/siman-0359.md` — Orach Chaim Siman 359 (2/2 se’ifim verified; SHA-256 `98dbd56904b48be5d7831f69931bc4b3c98079cc1d6ebbbb338ae72367b9b9af`).
- `workstreams/antigravity/completed/orach-chaim/siman-0360.md` — Orach Chaim Siman 360 (13/13 se’ifim verified; SHA-256 `d9cbd3eb4f6c1445b9a0d7b55321725ddef60c107effa364562f50a652ab34c5`).
- `workstreams/antigravity/completed/orach-chaim/siman-0361.md` — Orach Chaim Siman 361 (5/5 se’ifim verified; SHA-256 `5e225198a9cd7e947ab960a1a16e7d4125abd07bc60406e0784bd2d8c6846cf6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0362.md` — Orach Chaim Siman 362 (37/37 se’ifim verified; SHA-256 `85cd309aed73076c0a0652e87a80ddca2dd31ab44089e6a613bcb073b3831b20`).
- `workstreams/antigravity/completed/orach-chaim/siman-0363.md` — Orach Chaim Siman 363 (63/63 se’ifim verified; SHA-256 `7bdfba379cfe97439fdd70a3c174bf6bf4cb9cce66bf1419dc5946083422f7ba`).
- `workstreams/antigravity/completed/orach-chaim/siman-0364.md` — Orach Chaim Siman 364 (9/9 se’ifim verified; SHA-256 `b5caf864b0d521dc4bcb8995860ec5e9e41bdf812fb4d6197d20357e4c1c4271`).
- `workstreams/antigravity/completed/orach-chaim/siman-0365.md` — Orach Chaim Siman 365 (24/24 se’ifim verified; SHA-256 `603777a14a5f62ba915a0a21aa2f3708dcf1b2341eb3c684724ed6036bb78045`).
- `workstreams/antigravity/completed/orach-chaim/siman-0366.md` — Orach Chaim Siman 366 (25/25 se’ifim verified; SHA-256 `2053f94a57a9ea6867142a871ef1b3a00f2e276a7efcdd2a79d085765976d742`).
- `workstreams/antigravity/completed/orach-chaim/siman-0367.md` — Orach Chaim Siman 367 (9/9 se’ifim verified; SHA-256 `36d36f16a337afc8c79e0dc1070410ba919fcd6d6b4a90c71cb9a5200a4832f6`).
- `workstreams/antigravity/completed/orach-chaim/siman-0368.md` — Orach Chaim Siman 368 (7/7 se’ifim verified; SHA-256 `24eeea94ad968a0024b077d8303628656e8802abca58f79ab04c7fc3c77d102c`).
- `workstreams/antigravity/completed/orach-chaim/siman-0369.md` — Orach Chaim Siman 369 (3/3 se’ifim verified; SHA-256 `afb0e77ff1eb68c3c507544ec3941b4c08de513687c89f0ab719da81f9c18110`).
- `workstreams/antigravity/completed/orach-chaim/siman-0370.md` — Orach Chaim Siman 370 (21/21 se’ifim verified; SHA-256 `b7a144f4a993a4d76d87be67fcba7108dda3607efb4e424b10728028d57f3ad0`).
- `workstreams/antigravity/completed/orach-chaim/siman-0371.md` — Orach Chaim Siman 371 (7/7 se’ifim verified; SHA-256 `774b80a504eab691f243992a6ce628b80815d69a0d09795dc935d38d713e2fec`).
- `workstreams/antigravity/completed/orach-chaim/siman-0372.md` — Orach Chaim Siman 372 (32/32 se’ifim verified; SHA-256 `fd6e1d0e13f550d1fe92fede08dcf0fca42c62fb99c19138dd49e5a970d3db1b`).
- `workstreams/antigravity/completed/orach-chaim/siman-0373.md` — Orach Chaim Siman 373 (4/4 se’ifim verified; SHA-256 `14ebef2931d9c280effab92da74127a52deaed459d08d7af0e1883018e9ec21d`).
- `workstreams/antigravity/completed/orach-chaim/siman-0374.md` — Orach Chaim Siman 374 (7/7 se’ifim verified; SHA-256 `6382f3cf102a41d420d8974ceee5da9ba0e41ae3e582899991fc929785b5c4a7`).

## Material source anomalies & open questions

- **242:8** — Pinned export cites `(שמות כ ט)` for `"וביום השביעי תשבות"` (Ex. 23:12 / 34:21); verse quote preserved, disputed pointer omitted.
- **242:10** — Malformed citation `וכן משמע בשבת).`; substantive discussion preserved without adding unverified folio.
- **242:19** — Author leaves `צריך עיון קצת` on Rambam ruling like Rav and Shmuel; retained as open.
- **242:25** — Stray parenthesis `בכריתות)` without folio; Keritot reference retained without adding folio.
- **242:35** — Author flags Tosefta Beitzah 4:2 as `צריך עיון גדול`; retained as open.
- **242:44** — Author notes `ועיין פסחים קיב ב, וצריך עיון`; retained as open.
- **243:2** — Pinned export cites `(נחמיה יג יג)` for Nehemiah 13:16–17; substance retained, disputed pointer omitted.
- **244:10** — Author leaves `ולדינא צריך עיון` on building construction in another city where ownership is not publicized; retained as open.
- **244:22** — Author notes R. Zalman’s distinction between customs and salt boiling is unclear (`לא נתבררו אצלי`) and rules like Magen Avraham and Pri Megadim.
- **246:3** — Author notes `צ״ע` why Tur and Shulchan Aruch omitted Tosafot on leasing utensils on Friday.
- **246:18** — Author notes Ateret Zekenim attributes a lenient riding ruling to Levush 305 that is not found there.
- **249:7** — Author leaves `צ״ע` on eating a festive meal on Hoshana Rabbah before Shemini Atzeret (especially on Friday).
- **249:10** — Author notes Taz subpar. 2 requires study (`צ״ע`).
- **249:12** — Pinned export has corrupt phrase `והעושיהו לא ניתן להשבון` in Or Zarua quote; substantive ruling preserved.
- **250:3** — Author notes R. Zalman’s Kuntres Acharon requires study (`צ״ע`).
- **250:4** — Pinned export cites `242:40` for preparing for Shabbat all week; that discussion (Shammai) appears at `242:45`. Edition cites siman 242 without the disputed se’if pointer.
- **251:3** — Author notes Magen Avraham subpar. 6 requires study (`צ״ע`).
- **252:4** — Author leaves `צ״ע לדינא` on Torah liability for placing food in an oven on Shabbat near dark so cooking occurs after Shabbat.
- **252:18** — Author wonders why Tur and Shulchan Aruch wrote `מצווה` instead of `חובה` for checking garments on Friday near dark.
- **253:2, 253:3, 253:5, 253:15** — Author notes `צע״ג` on Tur CM 155, Yerushalmi vs. Rambam variant on dung fuel, and `צ״ע` on omissions of Shabbat 37b and 37a; all retained.
- **253:38** — Pinned export cites se’if 23 for returning after setting on the ground; that discussion appears at se’if 19 in the same export. Edition points to se’if 19.
- **254:1, 254:21** — Author notes `צע״ג` on Tosafot Shabbat 37a and `צ״ע` on Rambam on lupines vs. Shabbat 74a; retained.
- **254:9** — Pinned export cites `253:27` for deliberate vs. forgotten shehiyah; that discussion appears at `253:28`. Edition points to `253:28`.
- **256:2** — Author notes Rambam omitted hiding the shofar on the spot (Shabbat 35b).
- **257:6, 257:16** — Author notes `צ״ע` on Rashbam/Rashi equating hatmanah with shehiyah, and on omissions of Shabbat 48a (basket atop sesame vs. olive pomace).
- **259:3, 259:8** — Author notes `צ״ע` on Bach regarding repeated use not designating stones; pinned export reads `אלא לפתוח התנור` in the clause justifying telling a non-Jew to close the oven door (`לסתום פי התנור`) — edition preserves the intended meaning (closing).
- **260:6** — Author notes he does not know the reason for Kol Bo’s custom to trim left-hand nails before right (`ולא ידעתי טעמו`).
- **261:12, 261:16** — Author wonders at Taz (subpar. 1) forbidding utensil immersion during bein hashemashot via gifting to a non-Jew, and rejects Dagul MeRevavah’s distinction between accepting tosefet vs. actual Shabbat sanctity before nightfall (`איני יודע טעם בזה`).
- **262:5** — Author concludes with cross-reference to Shabbat 113a, 119a, and Rambam ch. 30, noting `צ״ע קצת`; retained as open.
- **263:2, 263:9, 263:12, 263:19, 263:22, 263:26** — Author notes he did not find the Yerushalmi citations for Shabbat/Yom Tov candle blessings; pinned export cites `סימן קצ״ח` for Havdalah by a blind person (actually Siman 298) and `מג״א בסימן קס״א סק״י` (typo for `רס״א` 261:10); author leaves `צ״ע לדינא` on household dragging (*gerirah d’gerirah*) and `צ״ע` on saying *Retzei* after saying *HaMavdil* mid-meal.
- **265:2** — Author notes `צ״ע` on Rashi and Beit Yosef explaining oil taken from a separate perforated vessel above a lamp as `מכבה` (Rashi begins with `מוקצה` and ends with `מכבה`).
- **266:14, 266:19, 266:22** — Author notes `צ״ע` on Magen Avraham (subpar. 7) regarding *shevitat behemto* in the wagon case, notes surprise that Ra’avad did not challenge Rambam on carrying a found purse under 4 *amot* (later located in Avodah Zarah 70a), and leaves Rambam’s Mishnah Commentary on the outer courtyard as `צ״ע בכל זה`.
- **268:2, 268:10, 268:14** — Author notes he does not know why Ashkenazim omit *Yismechu* in Ma’ariv (`ולא ידעתי טעם לזה`), leaves Beit Yosef 268:4 (bare mention of Shabbat in weekday Amidah) as `צע״ג`, and pinned export cites Ex. 20:7 for `זכור את יום השבת לקדשו` (Ex. 20:8; disputed pointer omitted).
- **271:1, 271:11, 271:15, 271:30** — Pinned export cites Ex. 20:7 in baraita quote for `זכור את יום השבת לקדשו` (Ex. 20:8; disputed pointer omitted); author flags `צע״ג` on astrology-based Kiddush timing, `צ״ע` on bundling rabbinic mitzvot (Sotah 8a vs. Berachot 49a), and `צ״ע` on drinking less than a cheekful (Tosafot vs. Mordechai) while permitting it in *sha’at hadechak*.
- **273:10** — Pinned export cites `סימן קס״ג` for courtyard eating/candle blessing (typo for `רס״ג` 263:4; edition points to `סימן רס״ג`); author notes `צ״ע` on Magen Avraham subpar. 14 regarding relying on synagogue Kiddush.
- **274:2, 274:3** — Author notes he did not find Kol Bo’s Mekhilta quote in our Mekhilta, and leaves the Vilna Gaon’s custom of slicing both loaves at every meal as `צע״ג`.
- **275:11, 275:13** — Author notes he does not know why Rambam omitted both the *adam chashuv* leniency and the bonfire prohibition (and why Tur/SA omitted R. Yishmael ben Elisha’s exception), and offers suggested explanations.
- **276:1, 276:17** — Pinned export has bracketed correction `[סימן קכ״ה] (שכה)` for Siman 325 and typo `סקי״י` in Taz cross-reference; edition cites Siman 325 and `ט״ז שם` without corrupt numeral.
- **279:6, 279:8** — Author flags Bach permitting moving an extinguished lamp as *graf shel re’i* even for non-*istenis* as `צע״ג`, and leaves Magen Avraham subpar. 6 on Tashbetz and shaky sukkah as `צ״ע`.
- **281:1, 281:8** — Author leaves as `צ״ע` why Rif, Rambam, Rosh, and Tur omitted the Megillah 23a passage, and why Masechet Soferim (chs. 18–19) and custom omit the Shabbat Musaf song (`הזי״ו ל״ך`).
- **282:2, 282:10** — Pinned export has minor transposition typo `הג״ן סדרות` for `נ״ג` (53); author corrects Magen Avraham subpar. 6’s citation of Rivash (321) and Rokeach (53, 56) regarding minors being called among the seven.
- **284:7** — Pinned export contains raw wikilink artifact `ה[[טור אורח חיים רפד|טור]`; edition renders `הטור` / the Tur.
- **285:2, 285:13** — Pinned export cites `(נחמיה ט ג)` for Nehemiah 8:8 (disputed pointer omitted); author leaves as `צ״ע` Knesset HaGedolah on reading the regular weekly Haftarah during the Four Parshiyot after *shnayim mikra*.
- **286:5, 286:9, 286:10** — Pinned export cites `(ישעיהו כט כד)` for Isaiah 29:23 (disputed pointer omitted); author did not find Beit Yosef’s citation of Rashba, and flags Rama se’if 1 (Musaf before Shacharit valid *b’di’avad*) as `צע״ג` (`ולמעשה יש להתיישב`).
- **287:2, 288:15** — Author notes he does not know who permitted printing direct healing petitions in Shabbat *Mi Shebeirach* (absent immediate danger), and leaves as `צ״ע` why Rav Papa did not suggest a nicer dining room or special utensils as a Shabbat distinction for the wealthy.
- **289:3** — Pinned export cites `בסימן רפ״ג` for *bezichin* before midday (typo for `סימן רפ״א` 281:3); edition points to Siman 281:3.
- **294:4, 294:12** — Author leaves as `צע״ג` why four distinctions are recited in *Atah Chonantanu* without a closing Havdalah blessing (later found in Mordechai); pinned export has minor OCR typo `וביום אי` for `וביום א׳` (Sunday).
- **296:14** — Author leaves as `צ״ע` whether Magen Avraham subpar. 7 meant reciting Havdalah without a cup with a blessing (rejecting his comparison to *Birkat HaMazon*).
- **298:4, 298:10, 298:16, 298:17** — Author leaves `צ״ע` on Ra’avad (searching for fire on Yom Kippur night), Rama of Fano (fire struck by a non-Jew on Motza’ei Shabbat), individual flame blessings contrary to Beit Hillel in Bavli (pinned export also has raw wikilink artifact `ה[תוספתא ברכות פרק ה|תוספתא פרק ה׳ דברכות]]`), and Geonim in Rashba (blind person’s cup-Havdalah).
- **299:13, 299:15, 299:16, 299:23** — Author notes printing errors in Taz subpar. 6 and rejects Magen Avraham subpar. 10’s objection from the Four Cups; notes puzzling internal tension in our text of the Rif (`כל היום` vs. `עד יום ג׳`); pinned export has typo `כבעל הלכות גדולות` for `בבעל הלכות גדולות`; author resolves puzzling Zohar wording (`עד דמבדלי על כסא`) as exclusive (`עד ולא עד בכלל`).
- **301:1, 301:2, 301:6, 301:9, 301:18, 301:24, 301:34, 301:63, 301:77, 301:82, 301:91, 301:101, 301:102** — Pinned export typos (`מהבית` for `מהביא`, `קדוש` for `קרוש`, `ומפץ שמע מינהייר`, `אמונתו` for `אומנתו`); author leaves `צ״ע`/`צע״ג` on shoulder-carrying small loads, Rambam’s unconditional quarter-*revi’it* for wine, Rambam omitting Yerushalmi on Median wheat, omission of reed mat (*mapatz*), Tosefta Beitzah 4:2 on half-measure, Hagahot Maimoniot on R. Meir, Magen Avraham subpar. 32 / Levush on bells, Magen Avraham subpar. 45 outside an eruv, and men wearing coarse sheets in rain; notes printing error in Magen Avraham subpar. 39 and misplaced Rema gloss in SA Se’if 30 (belongs to Se’if 29).
- **302:12, 302:18, 302:19, 302:23** — Author leaves `צ״ע`/`צע״ג` on Tur/SA omitting bed-making, the opinion forbidding all water-washing on leather, Magen Avraham subpar. 19 citing 301:46, and Shulchan Aruch Se’if 12 forbidding wiping a wet cup (noting universal lenient custom, Radbaz §213).
- **303:3, 303:14, 303:31** — Author notes Taz subpar. 1 is `צ״ע`, Taz on pins is unclear, Magen Avraham subpars. 7–8 are `צ״ע`, and forbidding a perforated pin fastening wraps is `צע״ג` (noting lenient custom per Shiltei Giborim); pinned export cites `מג״א סק״ב` in 303:31 (typo for subpar. 20/21; edition cites `מג״א` without disputed subpar.).
- **305:10, 305:19** — Author wonders at commentaries omitting the discrepancy between Tur/SA (forbidding goats’ udder-bags, omitting rams’ chest-leather) and Rambam 20:12, and notes Eliyah Rabbah subpar. 18 requires study (`צ״ע`).
- **306:11, 306:12, 306:22, 306:25** — Author notes paying cantors specifically for Shabbat and Beit Yosef 585 are `צ״ע` while defending the custom; identifies major printing error in Shulchan Aruch Se’if 11 and urges erasing the erroneous gloss claiming non-Hebrew script is only rabbinic; leaves `צ״ע` whether one desecrates Shabbat to save a willingly apostate daughter.
- **307:6, 307:16, 307:31, 307:33** — Author leaves `צ״ע` on Tur/SA Se’if 12 needing the business-document decree for high wall writing, Taz subpar. 3 forbidding Shabbat benefit from an uninstructed purchase, and separating definite tithes during *bein hashemashot* when preoccupied all day; notes the Talmudic source of Rambam 6:21 is unknown to him.
- **308:25, 308:28, 308:40, 308:48, 308:57, 308:61, 308:67** — Author leaves `צ״ע`/`צע״ג` on Magen Avraham subpar. 21 departing from Rashi on utensil-building, dissenting view rejecting mental designation for flax/wool on wounds, `בשר תפוח` tension between Rambam/Tur/SA and Tosafot/Rashi-in-Rif, pre-Shabbat *graf shel re’i* vs. Se’if 63, and Ba’al HaMa’or in Magen Avraham subpar. 71; identifies probable printing error in Tur/SA Se’if 11 (`מחט שלימה` for `מחט של יד`); pinned export cites `סעיף ב׳` for `סעיף כ׳` in 308:40.
- **309:3, 309:11** — Author notes Magen Avraham subpar. 3 (wedging a stone in a basket) appears erroneous (confirmed by Yerushalmi in Se’if 4), and notes Taz subpar. 1 leaves moving a tablecloth after candles are removed as `צ״ע` (resolved in Se’if 12).
- **310:10, 310:11, 310:13** — Author leaves `צ״ע` on Rema Se’if 7 implying empty purses are *melachto l’heter* per Rif/Rambam and on why a table drawer with coins would not be subordinate to the table; notes he does not have Ra’avan’s book on hand.

## Unresolved editorial issues

- None.

## Session log

### Session 1 (2026-12-05)
- **Siman 242 (45 se’ifim):** Completed, QA passed, published and verified (`058b6f2`). Session total: 45/45.

### Session 2 (2026-12-06)
- **Siman 243 (17 se’ifim):** Completed, QA passed, published and verified (`87a24e1`).
- **Siman 244 (24 se’ifim):** Completed, QA passed, published and verified (`14253d0`). Session total: 41/45.

### Session 3 (2026-12-06 — cap 250 se’ifim; completed at 248/250)
- **Simanim 245–262 (248 se’ifim):** All 18 simanim completed, QA passed, published and verified on primary & backup (`379b677` through `dc1ff8c`; final ledger `914be88`). Session total: 248/250.

### Session 4 (2026-12-06, in progress — cap 1,500 se’ifim)
- **Siman 263 (28 se’ifim):** Completed, QA passed, published and verified (`05dcdfc`).
- **Siman 264 (13 se’ifim):** Completed, QA passed, published and verified (`1720eb8`).
- **Siman 265 (13 se’ifim):** Completed, QA passed, published and verified (`69d4958`).
- **Siman 266 (28 se’ifim):** Completed, QA passed, published and verified (`8dbdc91`).
- **Siman 267 (8 se’ifim):** Completed, QA passed, published and verified (`4e862e0`). **Consistency Check #1 (Simanim 263–267, 90 se’ifim):** Passed (0 defects).
- **Siman 268 (18 se’ifim):** Completed, QA passed, published and verified (`760a327`).
- **Siman 269 (5 se’ifim):** Completed, QA passed, published and verified (`5636252`).
- **Siman 270 (3 se’ifim):** Completed, QA passed, published and verified (`fbfde40`).
- **Siman 271 (42 se’ifim):** Completed, QA passed, published and verified (`6782c39`).
- **Siman 272 (17 se’ifim):** Completed, QA passed, published and verified (`c1bb8e9`).
- **Siman 273 (10 se’ifim):** Completed, QA passed, published and verified (`b625a83`). **Consistency Check #2 (Simanim 268–273, 95 se’ifim):** Passed (0 defects).
- **Siman 274 (7 se’ifim):** Completed, QA passed, published and verified (`ae29bc7`).
- **Siman 275 (17 se’ifim):** Completed, QA passed, published and verified (`4ba54a3`).
- **Siman 276 (18 se’ifim):** Completed, QA passed, published and verified (`70e6c87`).
- **Siman 277 (12 se’ifim):** Completed, QA passed, published and verified (`2210b38`).
- **Siman 278 (2 se’ifim):** Completed, QA passed, published and verified (`3dd4c2d`).
- **Siman 279 (14 se’ifim):** Completed, QA passed, published and verified (`1b50242`).
- **Siman 280 (3 se’ifim):** Completed, QA passed, published and verified (`aea7b66`).
- **Siman 281 (8 se’ifim):** Completed, QA passed, published and verified (`0d87b0f`).
- **Siman 282 (18 se’ifim):** Completed, QA passed, published and verified (`5c7e216`). **Consistency Check #3 (Simanim 274–282, 99 se’ifim):** Passed (55.7%–84.9% compression, 1.30–1.44 EN/HE parity, 0 defects).
- **Siman 283 (3 se’ifim):** Completed, QA passed, published and verified (`404ad05`).
- **Siman 284 (15 se’ifim):** Completed, QA passed, published and verified (`af772d4`).
- **Siman 285 (13 se’ifim):** Completed, QA passed, published and verified (`7f37f3c`).
- **Siman 286 (17 se’ifim):** Completed, QA passed, published and verified (`5b19005`).
- **Siman 287 (3 se’ifim):** Completed, QA passed, published and verified (`0c49cb0`).
- **Siman 288 (17 se’ifim):** Completed, QA passed, published and verified (`d94b623`).
- **Siman 289 (5 se’ifim):** Completed, QA passed, published and verified (`dc721d9`).
- **Siman 290 (3 se’ifim):** Completed, QA passed, published and verified (`bfb7a05`).
- **Siman 291 (12 se’ifim):** Completed, QA passed, published and verified (`14bbfd7`).
- **Siman 292 (7 se’ifim):** Completed, QA passed, published and verified (`56a8d8e`).
- **Siman 293 (3 se’ifim):** Completed, QA passed, published and verified (`9d5698d`). **Consistency Check #4 (Simanim 283–293, 98 se’ifim):** Passed (69.8%–111.1% compression, 1.27–1.44 EN/HE parity, 0 defects).
- **Siman 294 (12 se’ifim):** Completed, QA passed, published and verified (`4d4744f`).
- **Siman 295 (4 se’ifim):** Completed, QA passed, published and verified (`9357e4a`).
- **Siman 296 (18 se’ifim):** Completed, QA passed, published and verified (`853dfd4`).
- **Siman 297 (7 se’ifim):** Completed, QA passed, published and verified (`a7ab99c`).
- **Siman 298 (18 se’ifim):** Completed, QA passed, published and verified (`e4f865c`).
- **Siman 299 (24 se’ifim):** Completed, QA passed, published and verified (`fa979ed`).
- **Siman 300 (4 se’ifim):** Completed, QA passed, published and verified (`9f93e2a`). **Consistency Check #5 (Simanim 294–300, 87 se’ifim):** Passed (74.4%–100.0% compression, 1.26–1.53 EN/HE parity, 0 defects).
- **Siman 301 (123 se’ifim):** Completed, QA passed, published and verified (`f230839`). **Consistency Check #6 (Mid-Siman 301:1–80, 80 se’ifim):** Passed (67.7% compression, 1.46 EN/HE parity, 0 defects).
- **Siman 302 (24 se’ifim):** Completed, QA passed, published and verified (`f77e29c`).
- **Siman 303 (32 se’ifim):** Completed, QA passed, published and verified (`231c7dc`). **Consistency Check #7 (301:81–123 + Simanim 302–303, 99 se’ifim):** Passed (49.7%–66.1% compression, 1.37–1.47 EN/HE parity, 0 defects).
- **Siman 304 (7 se’ifim):** Completed, QA passed, published and verified (`0f9a921`).
- **Siman 305 (22 se’ifim):** Completed, QA passed, published and verified (`1e84361`).
- **Siman 306 (25 se’ifim):** Completed, QA passed, published and verified (`a51ab11`).
- **Siman 307 (33 se’ifim):** Completed, QA passed, published and verified (`7ba5a24`). **Consistency Check #8 (Simanim 304–307, 87 se’ifim):** Passed (37.2%–60.5% compression, 1.35–1.51 EN/HE parity, 0 defects).
- **Siman 308 (75 se’ifim):** Completed, QA passed, published and verified (`c9cd2bf`). **Consistency Check #9 (Siman 308, 75 se’ifim):** Passed (45.9% compression, 1.30 EN/HE parity, 0 defects).
- **Siman 309 (15 se’ifim):** Completed, QA passed, published and verified (`141adb8`).
- **Siman 310 (16 se’ifim):** Completed, QA passed, published and verified (`442a26f`).
- **Siman 311 (22 se’ifim):** Completed, QA passed, published and verified (`471465d`).
- **Siman 312 (11 se’ifim):** Completed, QA passed, published and verified (`cec4971`).
- **Siman 313 (33 se’ifim):** Completed, QA passed, published and verified (`0f6b103`). **Consistency Check #10 (Simanim 309–313, 97 se’ifim):** Passed (35.6%–51.5% compression, 1.35–1.46 EN/HE parity, 0 defects).
- **Siman 314 (26 se’ifim):** Completed, QA passed, published and verified (`2399a5b`).
- **Siman 315 (18 se’ifim):** Completed, QA passed, published and verified (`aab9c18`).
- **Siman 316 (38 se’ifim):** Completed, QA passed, published and verified (`13d4686`). **Consistency Check #11 (Simanim 314–316, 82 se’ifim):** Passed (33.5%–43.5% compression, 1.36–1.39 EN/HE parity, 0 defects).
- **Siman 317 (29 se’ifim):** Completed, QA passed, published and verified (`d6414f3`).
- **Siman 318 (58 se’ifim):** Completed, QA passed, published and verified (`2a1b209`). **Consistency Check #12 (Simanim 317–318, 87 se’ifim):** Passed (34.0%–40.0% compression, 1.31–1.34 EN/HE parity, 0 defects).
- **Siman 319 (42 se’ifim):** Completed, QA passed, published and verified (`53352cc`).
- **Siman 320 (36 se’ifim):** Completed, QA passed, published and verified (`9783eb9`). **Consistency Check #13 (Simanim 319–320, 78 se’ifim):** Passed (32.5%–34.5% compression, 1.32–1.35 EN/HE parity, 0 defects).
- **Siman 321 (45 se’ifim):** Completed, QA passed, published and verified (`3c0a2f9`).
- **Siman 322 (8 se’ifim):** Completed, QA passed, published and verified (`612f8fe`).
- **Siman 323 (12 se’ifim):** Completed, QA passed, published and verified (`5a62806`).
- **Siman 324 (13 se’ifim):** Completed, QA passed, published and verified (`f478d5f`). **Consistency Check #14 (Simanim 321–324, 78 se’ifim):** Passed (35.7%–39.4% compression, 1.26–1.32 EN/HE parity, 0 defects).
- **Siman 325 (32 se’ifim):** Completed, QA passed, published and verified (`19409d1`).
- **Siman 326 (13 se’ifim):** Completed, QA passed, published and verified (`d403424`).
- **Siman 327 (4 se’ifim):** Completed, QA passed, published and verified (`305ba87`). **Consistency Check #15 (Simanim 325–327, 49 se’ifim):** Passed (33.8%–46.7% compression, 1.32–1.37 EN/HE parity, 0 defects).
- **Siman 328 (58 se’ifim):** Completed, QA passed, published and verified (`d11a04f`).
- **Siman 329 (12 se’ifim):** Completed, QA passed, published and verified (`07c3467`).
- **Siman 330 (15 se’ifim):** Completed, QA passed, published and verified (`a80a8c1`).
- **Siman 331 (12 se’ifim):** Completed, QA passed, published and verified (`049b8c5`). **Consistency Check #16 (Simanim 328–331, 97 se’ifim):** Passed (72.1%–81.8% compression, 1.29–1.39 EN/HE parity, 0 defects).
- **Siman 332 (4 se’ifim):** Completed, QA passed, published and verified (`d9ca2d8`).
- **Siman 333 (7 se’ifim):** Completed, QA passed, published and verified (`e07e95e`).
- **Siman 334 (45 se’ifim):** Completed, QA passed, published and verified (`4cac45f`).
- **Siman 335 (9 se’ifim):** Completed, QA passed, published and verified (`a101874`). **Consistency Check #17 (Simanim 332–335, 65 se’ifim):** Passed (80.9%–94.2% compression, 1.29–1.40 EN/HE parity, 0 defects).
- **Siman 336 (38 se’ifim):** Completed, QA passed, published and verified (`102249f`).
- **Siman 337 (8 se’ifim):** Completed, QA passed, published and verified (`e7bbcde`). **Final Consistency Check #18 (Simanim 336–337, 46 se’ifim):** Passed (77.6%–91.2% compression, 1.27–1.29 EN/HE parity, 0 defects). Cumulative Session 4: **1,489/1,500** (clean stop; Siman 338 has 15 se’ifim -> 1,504 > 1,500; total workstream: **1,823/5,467**; **96/456** simanim).

### Session 5 (Cap: 1,500 distinct new se’ifim; Siman 338–466 = 1,465 se’ifim)

- **Siman 338 (15 se’ifim):** Completed, QA passed, published and verified (`835bbec`).
- **Siman 339 (22 se’ifim):** Completed, QA passed, published and verified (`8880373`).
- **Siman 340 (35 se’ifim):** Completed, QA passed, published and verified (`f96ac97`).
- **Siman 341 (4 se’ifim):** Completed, QA passed, published and verified (`d2a405d`).
- **Siman 342 (4 se’ifim):** Completed, QA passed, published and verified (`66944ff`).
- **Siman 343 (8 se’ifim):** Completed, QA passed, published and verified (`b0ab3f8`).
- **Siman 344 (2 se’ifim):** Completed, QA passed, published and verified (`7e66f8b`). **Consistency Check #19 (Simanim 338–344, 90 se’ifim):** Passed (65.3%–104.5% compression, 1.24–1.35 EN/HE parity, 0 defects).
- **Siman 345 (46 se’ifim):** Completed, QA passed, published and verified (`5a6db36`).
- **Siman 346 (12 se’ifim):** Completed, QA passed, published and verified (`2c5810e`).
- **Siman 347 (19 se’ifim):** Completed, QA passed, published and verified (`8637a05`).
- **Siman 348 (6 se’ifim):** Completed, QA passed, published and verified (`40c785c`).
- **Siman 349 (7 se’ifim):** Completed, QA passed, published and verified (`266f5d3`).
- **Siman 350 (7 se’ifim):** Completed, QA passed, published and verified (`6fe3c7f`). **Consistency Check #20 (Simanim 345–350, 97 se’ifim):** Passed (68.6%–114.3% compression, 1.22–1.51 EN/HE parity, 0 defects).
- **Siman 351 (5 se’ifim):** Completed, QA passed, published and verified (`a8ac213`).
- **Siman 352 (3 se’ifim):** Completed, QA passed, published and verified (`2a0524e`).
- **Siman 353 (6 se’ifim):** Completed, QA passed, published and verified (`dba4d8b`).
- **Siman 354 (4 se’ifim):** Completed, QA passed, published and verified (`d3d552f`).
- **Siman 355 (21 se’ifim):** Completed, QA passed, published and verified (`17b3b57`).
- **Siman 356 (7 se’ifim):** Completed, QA passed, published and verified (`3c05969`).
- **Siman 357 (8 se’ifim):** Completed, QA passed, published and verified (`e15b4ce`).
- **Siman 358 (25 se’ifim):** Completed, QA passed, published and verified (`9511d7e`).
- **Siman 359 (2 se’ifim):** Completed, QA passed, published and verified (`c6a4aeb`).
- **Siman 360 (13 se’ifim):** Completed, QA passed, published and verified (`7b7d5c3`).
- **Siman 361 (5 se’ifim):** Completed, QA passed, published and verified (`9d75c6f`). **Consistency Check #21 (Simanim 351–361, 99 se’ifim):** Passed (74.6%–129.7% compression, 1.26–1.51 EN/HE parity, 0 defects).
- **Siman 362 (37 se’ifim):** Completed, QA passed, published and verified (`ae06efc`).
- **Siman 363 (63 se’ifim):** Completed, QA passed, published and verified (`e9c6294`). **Consistency Check #22 (Simanim 362–363, 100 se’ifim):** Passed (83.7%–85.7% compression, 1.23–1.27 EN/HE parity, 0 defects).
- **Siman 364 (9 se’ifim):** Completed, QA passed, published and verified (`0ad66e2`).
- **Siman 365 (24 se’ifim):** Completed, QA passed, published and verified (`e4866df`).
- **Siman 366 (25 se’ifim):** Completed, QA passed, published and verified (`9f4852a`).
- **Siman 367 (9 se’ifim):** Completed, QA passed, published and verified (`7974139`).
- **Siman 368 (7 se’ifim):** Completed, QA passed, published and verified (`550d6b7`).
- **Siman 369 (3 se’ifim):** Completed, QA passed, published and verified (`b1e3470`).
- **Siman 370 (21 se’ifim):** Completed, QA passed, published and verified (`4e7a7f1`). **Consistency Check #23 (Simanim 364–370, 98 se’ifim):** Passed (65.7%–91.2% compression, 1.27–1.48 EN/HE parity, 0 defects).
- **Siman 371 (7 se’ifim):** Completed, QA passed, published and verified (`ec64c34`).
- **Siman 372 (32 se’ifim):** Completed, QA passed, published and verified (`395c2b4`).
- **Siman 373 (4 se’ifim):** Completed, QA passed, published and verified (`2062352`).
- **Siman 374 (7 se’ifim):** Drafted, source-checked, bilingual-checked, QA passed (`siman-0374.md`, 945 -> 643 words, 68.0%; 0 errors). Cumulative Session 5: 534/1,500 (total workstream: 2,357/5,467).

## Exact next action

Draft Orach Chaim, Siman 375, Se’if 1 (8 se’ifim in the authoritative export).
