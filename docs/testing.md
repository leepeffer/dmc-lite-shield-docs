# Board Testing

Tick **Pass** or **Fail**. Leave untested items blank and add a note.

!!! warning "Before you start"
    - RJ45 pins **2 and 6 are active outputs, not ground** ([Wiring](hardware/wiring.md)).
    - Upload **both** M7 and M4 ([Flash Arduino](setup/firmware.md)).

<div id="board-checklist">
<noscript>Enable JavaScript to save results, or print this page.</noscript>
<div class="test-tools" hidden>
<label for="test-record">Board test record</label>
<select id="test-record"></select>
<button type="button" id="test-new">New board test</button>
<button type="button" id="test-download">Download results</button>
<button type="button" id="test-print">Print / save PDF</button>
</div>
<p id="test-save" role="status">Progress saves in this browser only. Download results to keep a backup.</p>
<p id="test-progress" role="status"></p>
<div class="test-fields">
<label>Tester<input data-field="tester" type="text" autocomplete="off"></label>
<label>Board name / number<input data-field="board" type="text" autocomplete="off"></label>
<label>Test date<input data-field="date" type="date" autocomplete="off"></label>
<label>Motor / driver used<input data-field="drivers" type="text" autocomplete="off"></label>
<label>Camera / cable<input data-field="camera" type="text" autocomplete="off"></label>
</div>
<section class="test-section"><h2 id="test-stage-1">1. Visual check & fit</h2><p>Disconnect all power.</p>
<div class="test-row" data-test="s1-1"><p id="s1-1">No damage, loose parts, or bent pins.</p><div class="test-options" role="group" aria-labelledby="s1-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s1-2"><p id="s1-2">All four driver chips are seated and oriented correctly.</p><div class="test-options" role="group" aria-labelledby="s1-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s1-3"><p id="s1-3">Shield fits the GIGA without force.</p><div class="test-options" role="group" aria-labelledby="s1-3"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-1" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-2">2. Power & Dragonframe connection</h2><p>Keep motor power off.</p>
<div class="test-row" data-test="s2-3"><p id="s2-3">Board connects to Dragonframe.</p><div class="test-options" role="group" aria-labelledby="s2-3"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="power-12v"><p id="power-12v">Board runs from 12 V with USB connected (if used).</p><div class="test-options" role="group" aria-labelledby="power-12v"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-2" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-3">3. E-stop & restart</h2><p>Test at low speed with clear travel. Keep a physical power cutoff ready: the E-stop does not cut motor power.</p>
<div class="test-row" data-test="s3-1"><p id="s3-1">E-stop stops moving motors.</p><div class="test-options" role="group" aria-labelledby="s3-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s3-2"><p id="s3-2">Releasing E-stop does not restart movement.</p><div class="test-options" role="group" aria-labelledby="s3-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s3-4"><p id="s3-4">Power-cycling and reconnecting USB cause no movement or triggers.</p><div class="test-options" role="group" aria-labelledby="s3-4"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-3" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-4">4. Motor ports</h2><p>Jog each port both ways, slow and normal. Check its STEP LED and return to start. Power off before you swap cables.</p>
<div class="test-row" data-test="s4-1"><p id="s4-1">Channel 1 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-2"><p id="s4-2">Channel 2 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-3"><p id="s4-3">Channel 3 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-3"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-4"><p id="s4-4">Channel 4 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-4"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-5"><p id="s4-5">Channel 5 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-5"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-6"><p id="s4-6">Channel 6 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-6"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-7"><p id="s4-7">Channel 7 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-7"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-8"><p id="s4-8">Channel 8 runs smoothly.</p><div class="test-options" role="group" aria-labelledby="s4-8"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-11"><p id="s4-11">Multiple motors run together.</p><div class="test-options" role="group" aria-labelledby="s4-11"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s4-10"><p id="s4-10">DB37 output works (if used), with all RJ45 ports unplugged.</p><div class="test-options" role="group" aria-labelledby="s4-10"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-4" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-5">5. Triggers & camera</h2><p>Check that the accessory responds, not only the LED.</p>
<div class="test-row" data-test="s5-1"><p id="s5-1">Relay switches its accessory on and off.</p><div class="test-options" role="group" aria-labelledby="s5-1"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s5-2"><p id="s5-2">Logic output triggers its accessory.</p><div class="test-options" role="group" aria-labelledby="s5-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s5-4"><p id="s5-4">SWITCH button triggers its action once per press.</p><div class="test-options" role="group" aria-labelledby="s5-4"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="s5-5"><p id="s5-5">Camera meter and shutter work in a short sequence.</p><div class="test-options" role="group" aria-labelledby="s5-5"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-5" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-6">6. Real shoot test</h2><p>Shoot with motion, camera, and accessories.</p>
<div class="test-row" data-test="s6-2"><p id="s6-2">No disconnects, missed shots, or motor drift.</p><div class="test-options" role="group" aria-labelledby="s6-2"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<div class="test-row" data-test="simple-restart"><p id="simple-restart">Board works after a full power cycle.</p><div class="test-options" role="group" aria-labelledby="simple-restart"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-6" rows="2"></textarea></label></section>
<section class="test-section"><h2 id="test-stage-7">7. Wrap up</h2><p>Note anything unusual, then download your results.</p>
<div class="test-row" data-test="simple-wrap"><p id="simple-wrap">Issues are fixed and retested, or noted.</p><div class="test-options" role="group" aria-labelledby="simple-wrap"><label><input type="checkbox" data-result="pass"> Pass</label><label><input type="checkbox" data-result="fail"> Fail</label></div></div>
<label class="test-notes">Notes (optional)<textarea data-field="notes-7" rows="2"></textarea></label></section>
</div>
