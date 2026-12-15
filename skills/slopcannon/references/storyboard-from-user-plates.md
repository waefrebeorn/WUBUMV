# Storyboard FROM user-supplied plates (likeness MVs)

Rule: storyboard means MORE IMAGES MADE FROM the images the user gave.
Text-only generic generation for a likeness subject is rejected on sight.

## Procedure
1. File user images as identity bank (`casting_user_supplied/`). Make 16:9 crops (face >=30% height after crop) + a contact BOARD.
2. Derive closed-lip neutral plates from open-smile sources via a free uncensored lane (nokeep web photo mode: upload photo, describe new scene, same face/wardrobe). Keep OPEN plates identity-only (they loop/pucker in i2v).
3. Each storyboard shot names its source plate + the new scene (lore-mapped: mine pickaxe, convertible, forehead macro, fries counter, piano). Variety = new locations/actions per shot, same locked face.
4. Gate every plate by vision (identity, mouth, hands, text). FAIL drifts get master-set repair, never beautify.
5. Video fires i2v ONLY from an approved plate (ref = user/derived plate path in job JSON). Bare t2v with a described look-alike is not a likeness shot.
6. Confirm + show packet before firing: sources, routes measured, landed takes, proposed shots. Wait for go.

## Lanes measured
- nokeep.ai web free (10/day, no account): text pilot + photo mode. API images route is text-only (no photo edit); web photo mode is the likeness route. Aspect text ignored (square/vertical) -> crop 16:9 in post.
- slop.cc Characters: canon+refs+sheet, but creation login-gated + paid Cannon Credits. No token = public sheets only.
- LoreMotion mvfire: jobs are {name,prompt,ref}; ref path must exist; refresh creds per job via poster.py creds.
