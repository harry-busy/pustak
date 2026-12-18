# Pustak Instagram review

The existing right-side panel is the live gallery at http://127.0.0.1:8766/Pustak-Instagram-Review.html. It checks the local prospects.json every10 seconds for research additions. Follower counts are dated snapshots, not live Instagram metrics.

For click-open offline review, open Pustak-Instagram-Review.html in a browser. Its current dataset and available portraits are embedded. Evidence links require internet. Choices belong to the browser and origin/path used; moving between localhost, file-open and another browser does not automatically transfer choices. Back up review before switching and restore the JSON backup in the destination.

Choose Founders, Creators, or Cinematographers & Storytellers. Qualified profiles are shown by default. Proposed leads are unverified and do not count toward the targets. Filters cover follower bands, niche, publicly stated geography, review status and search. Founders and creators have no follower floor; the professional film/story queue currently starts at1K. Film/story tags distinguish cinematography, visual storytelling and oral/performance storytelling. Young/student tags are used only where publicly evidenced.

Swipe right or press Right Arrow to Accept; swipe left or press Left Arrow to Reject. Buttons do the same. S skips; U undoes. Select Skipped to return to skipped cards. No review action sends any Instagram action.

Choices stay under the existing pustak-instagram-review-v1 local-storage namespace. New data merges by normalized handle and keeps choices. Corrections to source handles retain earlier choices through review ID redirects and show a profile-recheck note. A new choice confirms the corrected profile; the original stored choice is still retained in backups. Export decisions CSV includes original_handle and needs_profile_recheck when relevant.

Back up review saves all choices, including skipped. Restore review backup merges choices. Export decisions CSV includes accepted/rejected handles, queue, qualification and timestamps. Accepting a proposed lead does not qualify it. Downloads stay local.

prospects.json is the source of truth; prospects.csv is the flat export. Local live additions load automatically. For offline updates use Load updated prospects JSON. Import validates required qualification evidence; duplicate identities must be resolved by research. Source updates do not overwrite stored decisions.

Portraits are observed public profile images with source records. Where no permitted portrait is packaged or an image fails, the card shows labelled initials. No artificial portraits or marketing/repost/likeness rights are provided.

For a rebuild run python build_directory.py from this folder. Both build_directory.py and update_pustak_followers.py publish the current source data and template, preserving accumulated research. Publish stages files before replacement. Research merging is handled by research/merge_pustak_research.py with adjacent archived research inputs; pending new worker inputs are validated before publication.

coverage.json and RESEARCH-STATUS.md contain actual counts and gaps. The targets are1,000 qualified founders,1,000 creators and1,000 additional cinematographers/storytellers, each identity counted once. Research remains incomplete. No outreach, engagement, account export, spending or paid connection has been performed.
