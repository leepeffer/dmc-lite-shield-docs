# Board Testing

Use this interactive checklist to test your board with your rig. Tick **Pass** or **Fail** as you go. Leave untested items blank and add a note.

!!! warning "Before you start"
    - **Check motor cables:** RJ45 pins **2 and 6 are active outputs, not ground** ([Wiring & Connections](hardware/wiring.md)).
    - **Firmware:** Upload **both** M7 and M4 ([Flash Arduino](setup/firmware.md)).

<div id="board-checklist">
<noscript>Enable JavaScript to save progress and download results. You can still print this page as a paper checklist.</noscript>
<div class="test-tools" hidden>
<label for="test-record">Board test record</label>
<select id="test-record"></select>
<button type="button" id="test-new">New board test</button>
<button type="button" id="test-download">Download results</button>
<button type="button" id="test-print">Print / save PDF</button>
</div>
<p id="test-save" role="status">Progress saves in this browser only. Download results to share or keep a backup. Clearing browser data removes saved tests.</p>
<p id="test-progress" role="status"></p>
<div class="test-fields">
<label>Tester<input data-field="tester" type="text" autocomplete="off"></label>
<label>Board name / number<input data-field="board" type="text" autocomplete="off"></label>
<label>Test date<input data-field="date" type="date" autocomplete="off"></label>
<label>Motor / driver used<input data-field="drivers" type="text" autocomplete="off"></label>
<label>Camera / cable<input data-field="camera" type="text" autocomplete="off"></label>
</div>
<section class="test-section"><h2 id="test-stage-1">1. Visual check & fit</h2><p>With all power disconnected, inspect the board and seat it onto the GIGA.</p>
<div class="test-row" data-test="s1-1"><p id="s1-1">Board looks undamaged, with no loose parts or bent pins.</p><div class="test-options" role="group" aria-labelledby="s1-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s1-2"><p id="s1-2">All four driver chips are seated squarely and oriented correctly.</p><div class="test-options" role="group" aria-labelledby="s1-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s1-3"><p id="s1-3">Shield fits securely on the GIGA without forcing or touching other parts.</p><div class="test-options" role="group" aria-labelledby="s1-3"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-1" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-2">2. Power & Dragonframe connection</h2><p>Keep motor power off. Flash both M7 and M4 with matching firmware.</p>
<div class="test-row" data-test="s2-3"><p id="s2-3">Board powers up and connects to Dragonframe normally.</p><div class="test-options" role="group" aria-labelledby="s2-3"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="rev3-12v"><p id="rev3-12v">Board runs from the 12 V input with USB connected (if used).</p><div class="test-options" role="group" aria-labelledby="rev3-12v"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-2" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-3">3. E-stop & restart</h2><p>Test at low speed with clear travel and a physical motor-power cutoff nearby. The shield's E-stop does not cut motor power.</p>
<div class="test-row" data-test="s3-1"><p id="s3-1">E-stop stops moving motors.</p><div class="test-options" role="group" aria-labelledby="s3-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s3-2"><p id="s3-2">Releasing E-stop does not resume movement by itself.</p><div class="test-options" role="group" aria-labelledby="s3-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s3-4"><p id="s3-4">Power-cycling and reconnecting USB causes no unexpected movement or triggers.</p><div class="test-options" role="group" aria-labelledby="s3-4"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-3" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-4">4. Motor ports</h2><p>For each port: jog both ways at slow and normal speed, check its blue STEP LED, and return to start. Power off before swapping cables.</p>
<div class="test-row" data-test="s4-1"><p id="s4-1">Channel 1 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-2"><p id="s4-2">Channel 2 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-3"><p id="s4-3">Channel 3 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-3"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-4"><p id="s4-4">Channel 4 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-4"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-5"><p id="s4-5">Channel 5 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-5"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-6"><p id="s4-6">Channel 6 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-6"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-7"><p id="s4-7">Channel 7 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-7"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-8"><p id="s4-8">Channel 8 works smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-8"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-11"><p id="s4-11">Multiple motors run together smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-11"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-10"><p id="s4-10">DB37 output works (if used).</p><div class="test-options" role="group" aria-labelledby="s4-10"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-4" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-5">5. Triggers & camera</h2><p>Test with your actual accessories—verify the accessory responds, not just the board LED.</p>
<div class="test-row" data-test="s5-1"><p id="s5-1">Relay switches its connected accessory on and off.</p><div class="test-options" role="group" aria-labelledby="s5-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s5-2"><p id="s5-2">Logic output triggers its connected accessory.</p><div class="test-options" role="group" aria-labelledby="s5-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s5-4"><p id="s5-4">External SWITCH button triggers the expected action cleanly without double-fires.</p><div class="test-options" role="group" aria-labelledby="s5-4"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s5-5"><p id="s5-5">Camera meter and shutter work across a short shooting sequence.</p><div class="test-options" role="group" aria-labelledby="s5-5"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-5" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-6">6. Real shoot test</h2><p>Run a normal test shoot with motion, camera, and accessories.</p>
<div class="test-row" data-test="s6-2"><p id="s6-2">Sequence completes without disconnects, missed shots, or motor drift.</p><div class="test-options" role="group" aria-labelledby="s6-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="simple-restart"><p id="simple-restart">Board still works normally after a full power cycle.</p><div class="test-options" role="group" aria-labelledby="simple-restart"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-6" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-7">7. Wrap up</h2><p>Record anything unusual or skipped, then download your results.</p>
<div class="test-row" data-test="simple-wrap"><p id="simple-wrap">Any issues are resolved and retested, or noted for follow-up.</p><div class="test-options" role="group" aria-labelledby="simple-wrap"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-7" rows="2"></textarea></label></section>
</div>
