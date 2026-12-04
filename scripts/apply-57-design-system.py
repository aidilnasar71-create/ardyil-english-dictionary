#!/usr/bin/env python3
"""Apply the ARDYIL design system, offline sound engine, and quiz contrast correction."""
from pathlib import Path
import sys

STYLE = r"""
<style id="ardyil-57-design-system">
/* ARDYIL design system — consistent controls, readable type, theme-aware contrast */
:root{
  --ardyil-control-radius:16px;
  --ardyil-control-height:48px;
  --ardyil-space-control:10px;
  --ardyil-focus-ring:3px;
}
body[data-ardyil-theme="ivory"]{
  --ardyil-button-start:#80603c;
  --ardyil-button-end:#ad8954;
  --ardyil-button-text:#fffdf8;
  --ardyil-control-surface:#fffdf8;
  --ardyil-control-border:#dfd4c3;
  --ardyil-text-strong:#282238;
  --ardyil-text-muted:#6f6878;
}
body[data-ardyil-theme="midnight"]{
  --ardyil-button-start:#b08a4d;
  --ardyil-button-end:#dfc182;
  --ardyil-button-text:#211a29;
  --ardyil-control-surface:#1d2030;
  --ardyil-control-border:#484152;
  --ardyil-text-strong:#f2eadc;
  --ardyil-text-muted:#c4bacb;
}
body[data-ardyil-theme="amethyst"]{
  --ardyil-button-start:#76518f;
  --ardyil-button-end:#b58bc7;
  --ardyil-button-text:#fffaff;
  --ardyil-control-surface:#30233d;
  --ardyil-control-border:#5b4868;
  --ardyil-text-strong:#f7effc;
  --ardyil-text-muted:#d0c1db;
}
body.darkmode{
  --bg:#171626;
  --paper:#242239;
  --ink:#f4f1ff;
  --muted:#c2bdd0;
  --line:#403b56;
  --accent:#d9bd83;
  --accent-soft:#393348;
  --ardyil-button-start:#b08a4d;
  --ardyil-button-end:#dfc182;
  --ardyil-button-text:#211a29;
  --ardyil-control-surface:#242239;
  --ardyil-control-border:#4b4561;
  --ardyil-text-strong:#f4f1ff;
  --ardyil-text-muted:#c2bdd0;
}
body[data-ardyil-theme]{
  color:var(--ardyil-text-strong);
  font-family:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  font-size:14px;
  line-height:1.62;
  text-rendering:optimizeLegibility;
  -webkit-font-smoothing:antialiased;
}
body[data-ardyil-theme] button,
body[data-ardyil-theme] input,
body[data-ardyil-theme] select,
body[data-ardyil-theme] textarea{
  font-family:inherit;
  -webkit-tap-highlight-color:transparent;
}
body[data-ardyil-theme] button{
  touch-action:manipulation;
  font-weight:750;
  letter-spacing:.005em;
}
body[data-ardyil-theme] .btn{
  min-height:var(--ardyil-control-height);
  padding:11px 16px;
  border:1px solid transparent;
  border-radius:var(--ardyil-control-radius);
  display:inline-flex;
  align-items:center;
  justify-content:center;
  gap:8px;
  font-size:13px;
  line-height:1.35;
  font-weight:800;
  text-align:center;
  white-space:normal;
  box-shadow:0 3px 0 rgba(28,22,39,.10);
  transition:background-color .16s ease,border-color .16s ease,box-shadow .16s ease,transform .16s ease,filter .16s ease;
}
body[data-ardyil-theme] .btn.primary{
  background:linear-gradient(125deg,var(--ardyil-button-start),var(--ardyil-button-end))!important;
  color:var(--ardyil-button-text)!important;
  border-color:color-mix(in srgb,var(--ardyil-button-start) 72%,transparent)!important;
  box-shadow:0 4px 0 color-mix(in srgb,var(--ardyil-button-start) 64%,#17152b)!important;
}
body[data-ardyil-theme] #study-quiz #quizArea #quizNext.btn.soft:disabled{
  background-image:none!important;
  background-color:var(--accent-soft)!important;
  color:var(--ardyil-text-strong)!important;
  border-color:var(--line)!important;
  opacity:1!important;
  filter:none!important;
  box-shadow:none!important;
}
body[data-ardyil-theme="ivory"] #study-quiz #quizArea #quizNext.btn.soft:disabled{
  background:#f1e8d8!important;
  background-image:none!important;
  background-color:#f1e8d8!important;
  color:#282238!important;
  border-color:#e7dece!important;
  opacity:1!important;
  filter:none!important;
}
body[data-ardyil-theme="midnight"] #study-quiz #quizArea #quizNext.btn.soft:disabled{
  background:#393244!important;
  background-image:none!important;
  background-color:#393244!important;
  color:#f2eadc!important;
  border-color:#5b506a!important;
  opacity:1!important;
  filter:none!important;
}
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea #quizNext.btn.soft:disabled{
  background:#44334f!important;
  background-image:none!important;
  background-color:#44334f!important;
  color:#f3eafa!important;
  border-color:#665175!important;
  opacity:1!important;
  filter:none!important;
}
body[data-ardyil-theme] .btn.soft{
  background:var(--accent-soft)!important;
  color:var(--ardyil-text-strong)!important;
  border-color:var(--line)!important;
  box-shadow:none!important;
}
body[data-ardyil-theme] .btn.ghost{
  background:transparent!important;
  color:var(--ardyil-text-strong)!important;
  border-color:var(--line)!important;
  box-shadow:none!important;
}
body[data-ardyil-theme] .btn.danger{
  background:#fff0f2!important;
  color:#96364f!important;
  border-color:#efc5ce!important;
  box-shadow:none!important;
}
body[data-ardyil-theme] .btn.white{
  background:#fffdf8!important;
  color:#365e54!important;
  border-color:#e6e0d3!important;
}
body[data-ardyil-theme] .btn.glass{
  background:rgba(255,255,255,.14)!important;
  color:#fff!important;
  border-color:rgba(255,255,255,.42)!important;
  box-shadow:none!important;
}
body[data-ardyil-theme] .btn.mint{
  background:#e1f5eb!important;
  color:#176b52!important;
  border-color:#b8e1cb!important;
  box-shadow:none!important;
}
body[data-ardyil-theme] .btn.dark{
  background:#27243b!important;
  color:#fff!important;
  border-color:#4a4560!important;
}
body[data-ardyil-theme] .iconbtn,
body[data-ardyil-theme] .close{
  width:46px;
  min-width:46px;
  min-height:46px;
  height:46px;
  border:1px solid var(--ardyil-control-border);
  border-radius:14px;
  background:var(--ardyil-control-surface);
  color:var(--ardyil-text-strong);
  display:inline-grid;
  place-items:center;
  font-size:18px;
}
body[data-ardyil-theme] .feature,
body[data-ardyil-theme] .lesson-card,
body[data-ardyil-theme] .region,
body[data-ardyil-theme] .home-action,
body[data-ardyil-theme] .cefr-topic-button{
  border-radius:19px;
  border-color:var(--line);
  font-family:inherit;
  line-height:1.45;
  transition:transform .16s ease,border-color .16s ease,box-shadow .16s ease,filter .16s ease;
}
body[data-ardyil-theme] .feature,
body[data-ardyil-theme] .lesson-card,
body[data-ardyil-theme] .region,
body[data-ardyil-theme] .cefr-topic-button{
  color:var(--ardyil-text-strong);
}
body[data-ardyil-theme] .feature b,
body[data-ardyil-theme] .lesson-text b,
body[data-ardyil-theme] .region b,
body[data-ardyil-theme] .home-action b{
  color:var(--ardyil-text-strong);
  font-size:14px;
  line-height:1.35;
  font-weight:850;
}
body[data-ardyil-theme] .feature p,
body[data-ardyil-theme] .feature small,
body[data-ardyil-theme] .lesson-text small,
body[data-ardyil-theme] .region small,
body[data-ardyil-theme] .home-action small,
body[data-ardyil-theme] .page-intro,
body[data-ardyil-theme] .sub,
body[data-ardyil-theme] .muted,
body[data-ardyil-theme] .setting small,
body[data-ardyil-theme] .profile-media-note{
  color:var(--ardyil-text-muted)!important;
  font-size:12px;
  line-height:1.65;
}
body[data-ardyil-theme] .page-title,
body[data-ardyil-theme] .sectionhead h2,
body[data-ardyil-theme] .surface h3,
body[data-ardyil-theme] .modalhead h2{
  color:var(--ardyil-text-strong)!important;
  font-family:"Iowan Old Style","Palatino Linotype","Book Antiqua",Georgia,serif;
  font-weight:750;
  line-height:1.25;
  letter-spacing:-.025em;
}
body[data-ardyil-theme] .page-title{font-size:clamp(27px,5.8vw,36px)}
body[data-ardyil-theme] .sectionhead h2{font-size:clamp(19px,4.3vw,23px)}
body[data-ardyil-theme] .surface h3{font-size:18px}
body[data-ardyil-theme] .eyebrow,
body[data-ardyil-theme] .brandtag,
body[data-ardyil-theme] .sectionhead span{
  color:var(--accent)!important;
}
body[data-ardyil-theme] .pill{
  min-height:42px;
  padding:9px 14px;
  border-radius:999px;
  border:1px solid var(--line);
  background:var(--paper);
  color:var(--muted);
  font-size:12px;
  font-weight:800;
}
body[data-ardyil-theme] .pill.active{
  background:var(--accent-soft);
  color:var(--ink);
  border-color:var(--accent);
}
body[data-ardyil-theme] .quiz-choice{
  min-height:50px;
  padding:13px 15px;
  border:1px solid var(--line);
  border-radius:15px;
  background:var(--paper);
  color:var(--ink);
  font-size:13px;
  line-height:1.5;
  font-weight:700;
  text-align:left;
}
body[data-ardyil-theme] .field,
body[data-ardyil-theme] .search,
body[data-ardyil-theme] input:not([type="checkbox"]):not([type="radio"]):not([type="range"]):not([type="file"]),
body[data-ardyil-theme] textarea,
body[data-ardyil-theme] select{
  min-height:46px;
  border:1px solid var(--ardyil-control-border);
  border-radius:14px;
  background:var(--ardyil-control-surface);
  color:var(--ardyil-text-strong);
  font-size:13px;
  line-height:1.45;
}
body[data-ardyil-theme] input::placeholder,
body[data-ardyil-theme] textarea::placeholder{
  color:var(--ardyil-text-muted);
  opacity:.88;
}
body[data-ardyil-theme] .setting{
  min-height:58px;
  gap:12px;
  border-color:var(--line);
}
body[data-ardyil-theme] .setting b,
body[data-ardyil-theme] label{
  color:var(--ardyil-text-strong);
  font-size:13px;
  line-height:1.45;
}
body[data-ardyil-theme] .surface,
body[data-ardyil-theme] .account-profile-card,
body[data-ardyil-theme] .dash-panel{
  border-color:var(--line);
}
body[data-ardyil-theme] .actions{
  align-items:stretch;
  gap:10px;
}
body[data-ardyil-theme] .actions>.btn{
  flex:1 1 auto;
}
body[data-ardyil-theme] button:focus-visible,
body[data-ardyil-theme] input:focus-visible,
body[data-ardyil-theme] select:focus-visible,
body[data-ardyil-theme] textarea:focus-visible{
  outline:var(--ardyil-focus-ring) solid var(--accent)!important;
  outline-offset:3px!important;
  box-shadow:0 0 0 4px color-mix(in srgb,var(--accent) 20%,transparent);
}
body[data-ardyil-theme] button:disabled{
  opacity:.48;
  cursor:not-allowed;
  filter:saturate(.65);
}
body[data-ardyil-theme] .drawer-search input:focus-visible{
  outline:none!important;
  box-shadow:none!important;
}
body[data-ardyil-theme] .navbtn{
  min-height:48px;
  border-radius:14px;
  font-size:10px;
  font-weight:850;
}
body[data-ardyil-theme] #ardyilBottomNav .navbtn.active{
  background:var(--accent-soft);
  color:var(--ardyil-text-strong);
}
body[data-ardyil-theme] #ardyilBottomNav .navbtn .nav-label{
  color:inherit;
  font-size:10px;
  line-height:1.2;
  font-weight:850;
}
body[data-ardyil-theme] .drawer-link{
  min-height:54px;
  border-radius:15px;
  color:var(--ardyil-text-strong);
}
body[data-ardyil-theme] .drawer-link b{color:var(--ardyil-text-strong)}
body[data-ardyil-theme] .drawer-link small{color:var(--ardyil-text-muted)}
body[data-ardyil-theme] .setting-volume-controls{
  display:flex;
  align-items:center;
  gap:9px;
  flex-wrap:wrap;
}
body[data-ardyil-theme] .setting-volume-controls input[type="range"]{
  accent-color:var(--accent);
}
body[data-ardyil-theme] .ardyil-sound-style-setting{
  align-items:center;
}
body[data-ardyil-theme] #ardyilSoundStyle{
  width:min(190px,46vw);
  flex:0 1 190px;
}
body[data-ardyil-theme] .toast{
  background:#211e37;
  color:#fff;
  border:1px solid rgba(255,255,255,.15);
  box-shadow:0 12px 32px rgba(0,0,0,.25);
}

/* ARDYIL 57.1 — set a deliberate surface/text pair per quiz theme */
body[data-ardyil-theme="ivory"] #study-quiz .surface{
  background:#fffdf8!important;
  border-color:#e7dece!important;
  color:#282238!important;
}
body[data-ardyil-theme="midnight"] #study-quiz .surface{
  background:#1d2030!important;
  border-color:#3b3548!important;
  color:#f2eadc!important;
}
body[data-ardyil-theme="amethyst"] #study-quiz .surface{
  background:#30233d!important;
  border-color:#51405e!important;
  color:#f7effc!important;
}
/* ARDYIL 57.1 — quiz contrast correction */
body[data-ardyil-theme] #study-quiz .account-label,
body[data-ardyil-theme] #study-quiz .eyebrow,
body[data-ardyil-theme] #study-quiz #quizArea .progress-meta,
body[data-ardyil-theme] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme] #study-quiz #quizArea .progress-meta b,
body[data-ardyil-theme] #study-quiz #quizArea h3,
body[data-ardyil-theme] #study-quiz #quizIntro,
body[data-ardyil-theme] #study-quiz #quizExplain {
  opacity:1!important;
  text-shadow:none!important;
}
body[data-ardyil-theme="ivory"] #study-quiz .account-label,
body[data-ardyil-theme="ivory"] #study-quiz .eyebrow,
body[data-ardyil-theme="ivory"] #study-quiz #quizArea .progress-meta,
body[data-ardyil-theme="ivory"] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme="ivory"] #study-quiz #quizArea .progress-meta b,
body[data-ardyil-theme="ivory"] #study-quiz #quizArea h3,
body[data-ardyil-theme="ivory"] #study-quiz #quizIntro,
body[data-ardyil-theme="ivory"] #study-quiz #quizExplain {
  color:#282238!important;
}
body[data-ardyil-theme="ivory"] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme="ivory"] #study-quiz #quizIntro,
body[data-ardyil-theme="ivory"] #study-quiz #quizExplain {
  color:#62596b!important;
}
body[data-ardyil-theme="ivory"] #study-quiz #quizArea #quizNext.btn.soft:disabled {
  background-image:none!important;
  background-color:#e9dec8!important;
  color:#51452f!important;
  border:1px solid #c8b58c!important;
  opacity:1!important;
  box-shadow:0 3px 0 #b7a174!important;
}
body[data-ardyil-theme="midnight"] #study-quiz .account-label,
body[data-ardyil-theme="midnight"] #study-quiz .eyebrow,
body[data-ardyil-theme="midnight"] #study-quiz #quizArea .progress-meta,
body[data-ardyil-theme="midnight"] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme="midnight"] #study-quiz #quizArea .progress-meta b,
body[data-ardyil-theme="midnight"] #study-quiz #quizArea h3,
body[data-ardyil-theme="midnight"] #study-quiz #quizIntro,
body[data-ardyil-theme="midnight"] #study-quiz #quizExplain {
  color:#f2eadc!important;
}
body[data-ardyil-theme="midnight"] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme="midnight"] #study-quiz #quizIntro,
body[data-ardyil-theme="midnight"] #study-quiz #quizExplain {
  color:#c8c0cf!important;
}
body[data-ardyil-theme="midnight"] #study-quiz #quizArea #quizNext.btn.soft:disabled {
  background-image:none!important;
  background-color:#393447!important;
  color:#f4ead7!important;
  border:1px solid #72677d!important;
  opacity:1!important;
  box-shadow:0 3px 0 #292537!important;
}
body[data-ardyil-theme="amethyst"] #study-quiz .account-label,
body[data-ardyil-theme="amethyst"] #study-quiz .eyebrow,
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea .progress-meta,
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea .progress-meta b,
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea h3,
body[data-ardyil-theme="amethyst"] #study-quiz #quizIntro,
body[data-ardyil-theme="amethyst"] #study-quiz #quizExplain {
  color:#f7effc!important;
}
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea .progress-meta span,
body[data-ardyil-theme="amethyst"] #study-quiz #quizIntro,
body[data-ardyil-theme="amethyst"] #study-quiz #quizExplain {
  color:#d8c9e1!important;
}
body[data-ardyil-theme="amethyst"] #study-quiz #quizArea #quizNext.btn.soft:disabled {
  background-image:none!important;
  background-color:#493753!important;
  color:#f7effc!important;
  border:1px solid #80688d!important;
  opacity:1!important;
  box-shadow:0 3px 0 #30223a!important;
}


/* ARDYIL 57.1 final CTA contrast override: applied after all legacy theme rules. */
html body[data-ardyil-theme="ivory"] #study-quiz #quizArea button#quizNext.btn.soft:disabled{
  background:#e9dec8!important;background-image:none!important;background-color:#e9dec8!important;
  color:#282238!important;-webkit-text-fill-color:#282238!important;
  border:1px solid #c8b58c!important;opacity:1!important;filter:none!important;
}
html body[data-ardyil-theme="midnight"] #study-quiz #quizArea button#quizNext.btn.soft:disabled{
  background:#393244!important;background-image:none!important;background-color:#393244!important;
  color:#f4ead7!important;-webkit-text-fill-color:#f4ead7!important;
  border:1px solid #72677d!important;opacity:1!important;filter:none!important;
}
html body[data-ardyil-theme="amethyst"] #study-quiz #quizArea button#quizNext.btn.soft:disabled{
  background:#493753!important;background-image:none!important;background-color:#493753!important;
  color:#f7effc!important;-webkit-text-fill-color:#f7effc!important;
  border:1px solid #80688d!important;opacity:1!important;filter:none!important;
}

@media(hover:hover){
  body[data-ardyil-theme] .btn:not(:disabled):hover,
  body[data-ardyil-theme] .iconbtn:not(:disabled):hover{
    filter:brightness(1.04);
    box-shadow:0 5px 13px rgba(25,19,36,.13);
  }
  body[data-ardyil-theme] .feature:hover,
  body[data-ardyil-theme] .lesson-card:hover,
  body[data-ardyil-theme] .region:hover{
    border-color:var(--accent);
    box-shadow:0 8px 22px rgba(30,22,41,.09);
  }
}
@media(max-width:390px){
  body[data-ardyil-theme] .btn{padding:10px 12px;font-size:12px}
  body[data-ardyil-theme] .actions{gap:8px}
  body[data-ardyil-theme] #ardyilSoundStyle{width:100%;max-width:160px}
  body[data-ardyil-theme] .setting{gap:8px}
}
@media(prefers-reduced-motion:reduce){
  body[data-ardyil-theme] *,
  body[data-ardyil-theme] *::before,
  body[data-ardyil-theme] *::after{
    scroll-behavior:auto!important;
    animation-duration:.01ms!important;
    animation-iteration-count:1!important;
    transition-duration:.01ms!important;
  }
}
body.reduce-motion *,
body.reduce-motion *::before,
body.reduce-motion *::after{
  animation-duration:.01ms!important;
  animation-iteration-count:1!important;
  transition-duration:.01ms!important;
}

/* Last-loaded 57.2 readability corrections for light-theme surfaces. */
body[data-ardyil-theme] .nav-drawer .drawer-section-label{color:var(--ardyil-text-muted)!important}
body[data-ardyil-theme] .nav-drawer .drawer-group[open]>.drawer-section-label{color:var(--ardyil-text-strong)!important}
body[data-ardyil-theme] .nav-drawer .drawer-chevron{color:var(--ardyil-text-strong)!important}
body[data-ardyil-theme] .nav-drawer .drawer-link small,
body[data-ardyil-theme] .nav-drawer .drawer-link i,
body[data-ardyil-theme] .nav-drawer .drawer-brand small{color:var(--ardyil-text-muted)!important}
body[data-ardyil-theme] .nav-drawer .drawer-section-label{font-size:11px;letter-spacing:.10em}
body[data-ardyil-theme] .nav-drawer .drawer-link small{font-size:10px;line-height:1.45}
body[data-ardyil-theme] .muted,
body[data-ardyil-theme] .page-intro,
body[data-ardyil-theme] .feature p,
body[data-ardyil-theme] .lesson-text small{color:var(--ardyil-text-muted)!important}
body[data-ardyil-theme] .learning-intelligence-panel{
  background:linear-gradient(135deg,#211d3b 0%,#373064 58%,#155b68 100%)!important;
  border:1px solid #514977!important;color:#fff!important;
}
body[data-ardyil-theme] .learning-intelligence-panel .intel-kicker{color:#e3ddff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-head h3{color:#fff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-copy{color:#eeeaff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-status{color:#f7f4ff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-stat small{color:#e6e0ff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-stat b{color:#fff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-stat em,
body[data-ardyil-theme] .learning-intelligence-panel .intel-foot small{color:#e6e0f6!important}

</style>
"""

SOUND_SETTING = r"""
<label class="setting ardyil-sound-style-setting" id="ardyilSoundStyleSetting">
  <span><b>Karakter efek suara</b><small>Pilih gaya bunyi tombol, navigasi, latihan, dan pencapaian.</small></span>
  <select class="field" id="ardyilSoundStyle" aria-label="Karakter efek suara">
    <option value="soft">Lembut</option>
    <option value="classic" selected>Klasik</option>
    <option value="bright">Ceria</option>
  </select>
</label>
"""

SOUND_SCRIPT = r"""
<script id="ardyil-57-sound-engine">
(function(){
  'use strict';
  var PROFILE_KEY='ardyil57_sound_profile_v1';
  var validProfiles=['soft','classic','bright'];
  var soundProfile='classic';
  var soundContext=null;
  var patterns={
    tap:[[560,.055,0]],
    nav:[[470,.075,0],[690,.10,.055]],
    map:[[392,.09,0],[523,.09,.065],[659,.12,.13]],
    open:[[620,.075,0],[790,.11,.07]],
    lesson:[[523,.09,0],[587,.09,.07],[698,.13,.14]],
    panel:[[392,.09,0],[494,.09,.07],[587,.12,.14]],
    bookmark:[[659,.08,0],[880,.12,.075]],
    coin:[[784,.08,0],[988,.13,.07],[1175,.15,.14]],
    xp:[[523,.08,0],[659,.10,.07],[880,.14,.14]],
    success:[[523,.10,0],[659,.10,.085],[784,.16,.17]],
    error:[[246,.11,0],[196,.16,.10]],
    intro:[[440,.13,0],[554,.13,.10],[659,.20,.20]],
    complete:[[523,.10,0],[698,.13,.09],[880,.19,.19]],
    correct:[[523,.09,0],[659,.12,.08],[784,.16,.17]],
    wrong:[[220,.12,0],[175,.18,.11]],
    reveal:[[587,.09,0],[740,.13,.09],[880,.15,.18]],
    chat:[[440,.08,0],[587,.12,.08]],
    step:[[440,.08,0],[523,.11,.08]],
    quizpass:[[523,.08,0],[659,.10,.07],[784,.12,.14],[1047,.18,.22]],
    level:[[392,.11,0],[494,.11,.09],[659,.13,.18],[784,.18,.28]],
    celebrate:[[523,.10,0],[659,.11,.08],[784,.13,.17],[1047,.20,.27]],
    streak:[[659,.10,0],[784,.12,.09],[988,.16,.19]]
  };
  function readProfile(){
    try{
      var saved=localStorage.getItem(PROFILE_KEY);
      if(validProfiles.indexOf(saved)>=0)soundProfile=saved;
    }catch(_error){}
  }
  function play(kind){
    if(window.__ARDYIL_DISABLE_UI_SOUNDS__===true)return;
    if(kind==='mute')return;
    var appState=(typeof state!=='undefined'&&state)?state:null;
    if(appState&&appState.effectsEnabled===false)return;
    var amount=appState?Number(appState.effectsVolume===undefined?80:appState.effectsVolume):80;
    if(!Number.isFinite(amount))amount=80;
    var volume=Math.max(0,Math.min(100,amount))/100;
    if(volume<=0)return;
    var AudioCtor=window.AudioContext||window.webkitAudioContext;
    if(!AudioCtor)return;
    try{
      if(!soundContext)soundContext=new AudioCtor();
      if(soundContext.state==='suspended')soundContext.resume().catch(function(){});
      var profiles={
        soft:{wave:'sine',gain:.64,pace:1.12},
        classic:{wave:'sine',gain:.82,pace:1},
        bright:{wave:'triangle',gain:.88,pace:.91}
      };
      var profile=profiles[soundProfile]||profiles.classic;
      var sequence=patterns[kind]||patterns.tap;
      sequence.forEach(function(note){
        var frequency=note[0],duration=note[1]*profile.pace,offset=note[2]*profile.pace;
        var start=soundContext.currentTime+offset;
        var oscillator=soundContext.createOscillator();
        var envelope=soundContext.createGain();
        oscillator.type=profile.wave;
        oscillator.frequency.setValueAtTime(frequency,start);
        var peak=Math.max(.0001,Math.min(.18,(kind==='tap'?.055:.105)*volume*profile.gain));
        envelope.gain.setValueAtTime(.0001,start);
        envelope.gain.exponentialRampToValueAtTime(peak,start+.012);
        envelope.gain.exponentialRampToValueAtTime(.0001,start+duration);
        oscillator.connect(envelope);
        envelope.connect(soundContext.destination);
        oscillator.onended=function(){try{oscillator.disconnect();envelope.disconnect();}catch(_error){}};
        oscillator.start(start);
        oscillator.stop(start+duration+.015);
      });
    }catch(_error){}
  }
  window.playUiSound=play;
  readProfile();
  var selector=document.getElementById('ardyilSoundStyle');
  if(selector){
    selector.value=soundProfile;
    selector.addEventListener('change',function(){
      soundProfile=validProfiles.indexOf(selector.value)>=0?selector.value:'classic';
      try{localStorage.setItem(PROFILE_KEY,soundProfile);}catch(_error){}
      play('success');
      var notice=document.getElementById('toast');
      if(notice){
        notice.textContent='Karakter efek suara diperbarui.';
        notice.classList.add('show');
        window.clearTimeout(window.__ardyil57ToastTimer);
        window.__ardyil57ToastTimer=window.setTimeout(function(){notice.classList.remove('show');},1900);
      }
    });
  }
  var testButton=document.getElementById('soundTestButton');
  if(testButton)testButton.dataset.sfx='mute';
})();
</script>
"""

QUIZ_CONTRAST_STYLE = r"""
<style id="ardyil-57-1-quiz-contrast">
/* Last-loaded quiz palette: readable controls win over legacy button rules. */
html body[data-ardyil-theme="ivory"] #study-quiz .surface #quizArea #quizNext.btn.soft:disabled{
  background:#f1e8d8!important;
  background-image:none!important;
  background-color:#f1e8d8!important;
  color:#282238!important;
  -webkit-text-fill-color:#282238!important;
  border:1px solid #e7dece!important;
  opacity:1!important;
  filter:none!important;
  box-shadow:none!important;
}
html body[data-ardyil-theme="midnight"] #study-quiz .surface #quizArea #quizNext.btn.soft:disabled{
  background:#393244!important;
  background-image:none!important;
  background-color:#393244!important;
  color:#f2eadc!important;
  -webkit-text-fill-color:#f2eadc!important;
  border:1px solid #5b506a!important;
  opacity:1!important;
  filter:none!important;
  box-shadow:none!important;
}
html body[data-ardyil-theme="amethyst"] #study-quiz .surface #quizArea #quizNext.btn.soft:disabled{
  background:#44334f!important;
  background-image:none!important;
  background-color:#44334f!important;
  color:#f3eafa!important;
  -webkit-text-fill-color:#f3eafa!important;
  border:1px solid #665175!important;
  opacity:1!important;
  filter:none!important;
  box-shadow:none!important;
}
</style>
"""


UX_FIX_STYLE = r"""
<style id="ardyil-57-2-ux-contrast">
/* Apply after legacy theme/component CSS so contrast remains stable in every theme. */
body[data-ardyil-theme] .nav-drawer .drawer-section-label{color:var(--ardyil-text-muted)!important}
body[data-ardyil-theme] .nav-drawer .drawer-group[open]>.drawer-section-label{color:var(--ardyil-text-strong)!important}
body[data-ardyil-theme] .nav-drawer .drawer-chevron{color:var(--ardyil-text-strong)!important}
body[data-ardyil-theme] .nav-drawer .drawer-link small,
body[data-ardyil-theme] .nav-drawer .drawer-link i,
body[data-ardyil-theme] .nav-drawer .drawer-brand small{color:var(--ardyil-text-muted)!important}
body[data-ardyil-theme] .nav-drawer .drawer-section-label{font-size:11px;letter-spacing:.10em}
body[data-ardyil-theme] .nav-drawer .drawer-link small{font-size:10px;line-height:1.45}
body[data-ardyil-theme] .muted,
body[data-ardyil-theme] .page-intro,
body[data-ardyil-theme] .feature p,
body[data-ardyil-theme] .lesson-text small{color:var(--ardyil-text-muted)!important}
body[data-ardyil-theme] .learning-intelligence-panel{
  background:linear-gradient(135deg,#211d3b 0%,#373064 58%,#155b68 100%)!important;
  border:1px solid #514977!important;color:#fff!important;
}
body[data-ardyil-theme] .learning-intelligence-panel .intel-kicker{color:#e3ddff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-head h3{color:#fff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-copy{color:#eeeaff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-status{color:#f7f4ff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-stat small{color:#e6e0ff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-stat b{color:#fff!important}
body[data-ardyil-theme] .learning-intelligence-panel .intel-stat em,
body[data-ardyil-theme] .learning-intelligence-panel .intel-foot small{color:#e6e0f6!important}
</style>
"""


def main() -> int:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: apply-57-design-system.py <packaged-index.html>")
    path = Path(sys.argv[1])
    if not path.is_file():
        raise SystemExit(f"HTML file not found: {path}")
    html = path.read_text(encoding="utf-8")

    if 'id="ardyil-57-design-system"' not in html:
        if "</head>" not in html:
            raise SystemExit("HTML head closing tag not found.")
        html = html.replace("</head>", STYLE + "\n</head>", 1)

    if 'id="ardyilSoundStyle"' not in html:
        anchor = '<button class="btn soft" id="soundTestButton" type="button">Uji suara</button></div></div><label class="setting"><span><b>Ukuran teks</b>'
        if anchor not in html:
            raise SystemExit("Sound and text settings insertion point not found.")
        replacement = anchor.replace(
            "</div></div><label class=\"setting\"><span><b>Ukuran teks</b>",
            "</div></div>" + SOUND_SETTING + "<label class=\"setting\"><span><b>Ukuran teks</b>",
            1,
        )
        html = html.replace(anchor, replacement, 1)

    if 'id="ardyil-57-sound-engine"' not in html:
        if "</body>" not in html:
            raise SystemExit("HTML body closing tag not found.")
        body_end = html.rfind("</body>")
        if body_end < 0:
            raise SystemExit("Document body closing tag not found.")
        html = html[:body_end] + SOUND_SCRIPT + "\n" + html[body_end:]

    html = html.replace("ULTIMATE ENGLISH ACADEMY · 56.8", "ULTIMATE ENGLISH ACADEMY · 57.2")
    html = html.replace("ARDYIL OFFLINE EDITION · 56.8", "ARDYIL OFFLINE EDITION · 57.2")
    html = html.replace("ARDYIL 56.8 · ADAPTIVE LEARNING INTELLIGENCE", "ARDYIL 57.2 · ADAPTIVE LEARNING INTELLIGENCE")
    html = html.replace("ARDYIL 56.8 — COMPLETE MULTI-PAGE CURRICULUM", "ARDYIL 57.2 — COMPLETE MULTI-PAGE CURRICULUM")
    html = html.replace('<button class="btn primary" id="quizNext" disabled>', '<button class="btn soft" id="quizNext" disabled>')

    if 'id="ardyil-57-1-quiz-contrast"' not in html:
        body_end = html.rfind("</body>")
        if body_end < 0:
            raise SystemExit("HTML body closing tag not found for the final quiz contrast stylesheet.")
        html = html[:body_end] + QUIZ_CONTRAST_STYLE + "\n" + html[body_end:]

    if 'id="ardyil-57-2-ux-contrast"' not in html:
        body_end = html.rfind("</body>")
        if body_end < 0:
            raise SystemExit("HTML body closing tag not found for ARDYIL 57.2 readability fixes.")
        html = html[:body_end] + UX_FIX_STYLE + "\\n" + html[body_end:]

    path.write_text(html, encoding="utf-8")
    print("ARDYIL 57.2 design tokens, theme-readable navigation, analytics contrast, quiz contrast, and offline sound profiles applied.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
