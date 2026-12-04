from pathlib import Path
import re,sys,zipfile,collections,io,os
sys.stdout.reconfigure(encoding='utf-8')
z=zipfile.ZipFile(sys.argv[1])
assert z.comment==b'1ddf64d2e3635acea9b80e306a61aae2c5c8b3c1'
orig={i.filename[13:]:z.read(i) for i in z.infolist() if not i.is_dir()}
data=orig.copy()
def key(f):
 if f in data:return f
 matches=[k for k in data if k.endswith('/'+f) or k.endswith('/'+f+'.java')]
 assert len(matches)==1,(f,matches)
 return matches[0]
def edit(f,drop='',repl={},subs=()):
 k=key(f)
 s=data[k].decode()
 nl='\r\n' if '\r\n' in s else '\n'
 lines=s.splitlines()
 removes=set()
 for seg in drop.split():
  x=seg.split('-'); removes.update(range(int(x[0]),int(x[-1])+1))
 assert not removes.intersection(repl),f
 for i,a in repl.items():
  assert 0<i<=len(lines)
  lines[i-1]=a
 a=nl.join(l for i,l in enumerate(lines,1) if i not in removes)+(nl if s.endswith('\n') else '')
 for x,y in subs:
  assert x in a,(f,x)
  a=a.replace(x,y)
 data[k]=a.encode()
def swap(f,*pairs):edit(f,subs=pairs)
def remove(f):del data[key(f)]
def write(f,t):data[f]=t.encode()
res='mobile/src/stmobile/res/'
val=res+'values/'
for k in list(data):
 if ('meetune' in k.lower() or '/mobile/car/' in k or k.startswith('spotify/')
   or k.endswith(('/CarMediaSource.java','/CarLyrics.java','/BassSwap.java','/automotive_app_desc.xml','/ic_mobile_car.xml','/kemar_hrtf.py'))):
  del data[k]
edit('mobile/src/stmobile/AndroidManifest.xml','50-51 703-726 838-847 946-977')
edit('mobile/build.gradle','428-429')
edit('MobileMainApplication','159-162 1030-1032')
edit('SplashPresenter','230-232 234')
edit('QueuePlaybackMode','80 82-93',{79:'        return storedMode;'})
edit('SuggestionsController','727-734 787-791 823-829',{874:'        return getPrevious() != null;'})
edit('VideoStateController','618-621 708 711-714',{707:'        getPlayer().setVolume(getPlayerData().getPlayerVolume());'},[(' || (sOwnHistory != null && sOwnHistory.test(video))','')])
edit('VideoLoaderController','305-308 387-398 1219-1220',{1218:'        player.prebuildNextSource(formatInfo, shortsSwipe);'},[('prefetchLeadMs()', 'NextPrefetchPolicy.LEAD_WALL_MS')])
edit('MobilePlaybackActivity',
 '535-602 658-662 784-785 847-851 884 894 2576-2578 2647 2808-2810 2870-2871 3226-3296 3521-3523 4309 4324-4501 6942 8420-8423 9108 9147-9154 9292-9295 9703-9723 9733-9736 9837-9841 11528 11531 11540 11544 11601 11637 11648-11650 11656-11658 11661 11690-11692 11715-11722 11836-11876 12002 12304 12472 13895-13897 14150-14153 14267 14332',
 {712:'        // screen beneath counted as covered, and minimizing faded to black on some devices.',
  2807:'        } else if (mPlayer != null && !mIsInPip && !mSuppressAutoPip && !isFinishing()) {',
  3524:'        return bars;',
  3865:'            if (Build.VERSION.SDK_INT < 30) {',
  6941:'                // The stream can identify a live video before the metadata does.',
  9732:'        // Keep the foreground mini-player host visible even for a deep-linked video.',
  11530:'        return PlayerData.instance(this).getPlayerVolume();',
  11539:'     * The player menu uses the same volume range as Settings.',
  11638:'    private void showGlowSpeedSheet() {',
  11647:'        int[] labels = {R.string.mobile_settings_ambient_instant, R.string.mobile_settings_ambient_fast,',
  11652:'        int picked = AmbientGlow.speed(this);',
  11659:'                AmbientGlow.setSpeed(this, speed);',
  11660:'                applyAmbientSetting();'},
 [(' && !meeTuneSong()', ''),('meeTuneSong() ? R.string.meetune_sleep_end_of_song : ',''),('meeTuneSong() ? R.string.meetune_sleep_toast_end : ',''),('song ? R.string.meetune_volume : ',''),('else PlayerData.instance(MobilePlaybackActivity.this).setPlayerVolume(volume);','PlayerData.instance(MobilePlaybackActivity.this).setPlayerVolume(volume);'),('meeTune ? R.string.meetune_ambient_speed : ',''),('showGlowSpeedSheet(false)','showGlowSpeedSheet()')])
edit('MobilePlaybackService','535 625-633')
edit('MiniPlayerBridge','345-409',{59:'        /** Refresh the docked video card. */',410:'    /** Stop playback and finish the hidden player. */'})
edit('MobileMiniPlayerController','191-192',{190:'        MiniPlayerBridge.closeAll();',242:'        if (player == null || !MiniPlayerBridge.isActive()) {'})
edit('MobileBrowseActivity','941-942 2587 2590-2609 3004 3942-3948 4009-4011 4284 4920',{940:'        MiniPlayerBridge.closeAll();',958:'        if (player == null || !MiniPlayerBridge.isActive()) {',4008:'        List<DownloadItem> items = new ArrayList<>(DownloadRegistry.instance(this).itemsNewestFirst());'})
edit('HomePreviewPlayer','134 153')
edit('SleepTimer','28-29 55-58 69-76')
edit('Media3PlayerController',
 '31 158-175 177-180 642-646 1031-1052 1067-1072 1104-1114 1119-1124 1127-1184 1254-1255 1278 1345 1423-1429 1521-1522 1532-1551 1562-1569 1577 1579 1649-1676 1695 1764-1767',
 {1056:'    /** Route media controls through the active player controller. */',
  1258:'                UsageStats.playing(false);',
  1578:'            mEventListener.onSpeedChanged(speed);',
  1694:'        if (loudness != null && PlayerTweaksData.instance(mContext).isPlayerAutoVolumeEnabled()) {',
  1729:'        UsageStats.videoOpened();',
  1730:'        DiscordPresence.update(mContext, this);',
  1768:'        UsageStats.playing(isPlaying);'},
 [(' && !mFadingPause',''),(' / mTempoTrim',''),(' * mTempoTrim',''),(' * mFadeGain','')])
edit('Media3PlayerInitializer','109-110 491 496 533-534 540-546 582-613',
 {535:'            return new androidx.media3.exoplayer.audio.DefaultAudioSink.Builder(context)',
  539:'                            HeadphoneEq.processor(context)})',
  547:'                    .build();'},[('opusPrerollSkipEnabled(), mBassSwap)','opusPrerollSkipEnabled())'),(', BassSwap bassSwap)',')')])
edit('Media3TrackAdapter','122-128')
edit('Media3PlayerCache','162-225')
edit('AudioEffects','77-123 284-297',subs=[("MeeTune's Bass boost","Bass boost")])
edit('CastPickerSheet','27-29 31-33 149 244-276',subs=[(' && !car ?', ' ?')])
edit('BrowseTopBar','30-39 41-42',
 {40:'''        GreetingOverlay greeting = new GreetingOverlay((androidx.activity.ComponentActivity) activity,
                activity.findViewById(R.id.mobile_greet_overlay), activity.findViewById(R.id.mobile_blur_target));
        View brand = activity.findViewById(R.id.mobile_brand_glass);
        brand.setOnClickListener(v -> {
            if (mBack.getVisibility() == View.VISIBLE) onBack.run();
            else greeting.show();
        });
        brand.setOnLongClickListener(v -> {'''})
edit('GreetingOverlay','20 32 43 60 62 81-87 211-221 223 230-233 235 240-245 248 257 263',
 {28:' * with a greeting for the time of day, watch statistics, the focus timer and',
  59:'    public GreetingOverlay(ComponentActivity activity, View overlay, View blurTarget) {',
  199:'        return FocusTimer.minutes();',
  203:'        return FocusTimer.remainingMs() >= 0;',
  222:'        FocusTimer.nextMinutes();',234:'            FocusTimer.stop();',
  246:'        FocusTimer.start();',247:'        String message = mActivity.getString(R.string.mobile_focus_started, minutes);',
  256:'        long left = FocusTimer.remainingMs();',258:'        boolean running = left >= 0;',
  262:'            String remaining = String.format(java.util.Locale.getDefault(), "%d:%02d", left / 60_000, left / 1000 % 60);'})
k=key('GreetingOverlay')
write(k,re.sub(r'\bm?meeTune \? [^:\n]+ : ', '',data[k].decode(),flags=re.I))
edit('UsageStats','13-15 35-37 98 100-106 116 118-119 145-148 153-156 161-164',
 {27:' * Daily on-screen time, watch time and video opens for MeeTube.',
  28:' * Kept on this phone for 60 days.',
  99:'    private static void updateScreen() {',
  107:'        sScreen.setKind(sStarted.isEmpty() ? null : APP);',
  111:'    public static void playing(boolean playing) {',112:'        sPlayback.setKind(playing ? WATCH : null);',
  115:'    public static void videoOpened() {',120:'        add(VIDEOS, 1);'})
edit('AppShortcuts','32-34 60 66-71 85-89',{24:' * The launcher menu offers Shorts, Search and Subscriptions,',59:'                        glyph(app, R.drawable.ic_nav_subscriptions_fill), 2)));'})
edit('QuickActionsWidget','22',{10:'/** Quick access to search, voice search, Home, Shorts and Subscriptions. */'})
edit('BrandLabel','69',subs=[('R.id.meetune_brand_name','R.id.mobile_brand_original_colors')])
edit(val+'ids_motion.xml','15',{16:'    <item name="mobile_brand_original_colors" type="id" />'})
edit(val+'colors_mobile.xml','126-128')
edit(val+'dimens_mobile.xml','76-77')
edit(val+'styles_mobile.xml','816-836')
edit('activity_mobile_browse.xml','833-885')
edit('widget_quick_actions.xml','115-128')
edit('SettingsPages','201 205-215',subs=[('ic_meetune_addon','ic_settings_discord')])
write(res+'drawable/ic_settings_discord.xml',orig[res+'drawable/ic_meetune_addon.xml'].decode())
edit('Tiles','114-125 130-133 855-874 1386-1556')
edit('StoragePage','162 165-167 169 220 242-244',subs=[('values, songLine, clear','values, clear'),('TextView[] values, TextView songLine,','TextView[] values,')])
swap('NavStyle',('R.string.meetune_home','R.string.header_home'))
swap('EqualizerSheet',('context.getResources().getStringArray(R.array.meetune_eq_presets)[1]','context.getString(R.string.mobile_eq_bass_boost)'))
for fk,b in orig.items():
 if not fk.endswith('/strings_meetune.xml'):continue
 matches=re.search(r'<string-array name="meetune_eq_presets">\s*<item>.*?</item>\s*<item>(.*?)</item>',b.decode(),re.S)
 if matches:write(fk.replace('strings_meetune','strings_video_eq'),'<resources>\n    <string name="mobile_eq_bass_boost">'+matches[1]+'</string>\n</resources>\n')
edit('DiscordPresence','11 31 79 96',{27:"     * MeeTube's Discord application ID. An empty value",
 80:'        if (!DiscordAddon.videos(sContext)) return null;',
 87:'                    .put("type", "watching")',
 88:'                    .put("appId", MEETUBE_APP_ID)',
 89:'                    .put("name", "MeeTube")',
 94:'                    .put("url", "https://www.youtube.com/watch?v=" + video.videoId)',
 95:'                    .put("button", sContext.getString(com.liskovsoft.smartyoutubetv2.tv.R.string.discord_button_watch));'})
edit('DiscordPages','48-50')
edit('DiscordAddon','54 263-270')
edit(val+'strings_settings.xml','810-811 814',{353:'    <string name="mobile_settings_nav_style_summary">Tap a tab in the preview to see it switch.</string>',572:'    <string name="mobile_settings_customize_nav_summary">Style, size, glass, tabs, glow and labels</string>'},[('the channel or artist and the time','the channel and the time')])
for k in list(data):
 if k.startswith(res+'values') and k.endswith('.xml'):
  s=data[k].decode()
  a=re.sub(r'(?m)^[ \t]*<string name="(?:mobile_cast_car(?:_subtitle|_playing)?|discord_show_music(?:_summary)?|discord_button_listen)"[^>]*>.*?</string>\r?\n','',s)
  if a!=s:write(k,a)


edit('DownloadItem','47-48 201 222')
edit('DownloadJob','184 191-228')
edit('DownloadsBridge','63 74-83')
edit('DownloadOptions','139-157')
edit('PlaylistDownloads','58-62 84-86 105',{83:'                    DownloadOption option = AutoDownload.pick(options, quality);'})
edit('DownloadPicker','60-70 123 125 359-372',
 {59:'        int quality = context != null ? AutoDownload.defaultQuality(context) : AutoDownload.ASK;'},
 [(', boolean song)',')'),(', song);',');'),('clipStartMs, clipEndMs, bytes, false);','clipStartMs, clipEndMs, bytes);')])
swap('OpusPrerollRenderersFactoryTest',(', new BassSwap()',''))
swap('MobilePlaybackActivity',('            if (!shown && mCommentsPanel != null && !mCommentsPanel.isOpen()) {\n            }\n',''))


remove('GlassNavBar')
for k in list(data):
 if k.startswith(res+'drawable/') and (Path(k).name.startswith('ic_game_') or Path(k).name in ['glass_press_card.xml','ripple_round.xml']):del data[k]
edit('NavStyle','319-326',{27:" * MEETUBE(nav style): Settings > Customization > Nav bar style.",
 28:" * MeeTube uses the original bar. Glassy glass is a clearer pill whose lit tab is a"})
edit('NewTubeGlideModule','28-32 45-48',{27:"     * Limit concurrent decodes while the stream is preparing.",44:"     * Use a separate HTTP/2 client for thumbnails and artwork. The shared"})
edit('DiscordPresence','19',{18:'     * Report video playback as "Watching MeeTube". Discord runs the progress bar from'})
edit('DiscordPages','27-28',{26:' * Settings for the optional Discord add-on and video activity status.'})
edit('Presence','30',{29:' * Optional add-on for the "Watching" activity, loaded by reflection',127:'        a.put("type", 3); // Watching',130:'        a.put("status_display_type", 1); // Watching the channel'})
edit('ClipRanges','',{30:'         * keeps it stays seekable.'})
edit('GlassView','447',{448:'        // Reuse the rim and lens shaders while the view resizes.',534:'            if (mLens == null) mLens = new RuntimeShader(REFRACTION_AGSL);'})
edit('MobileActivity','',{492:"        // 11-15 kept two solid bands where the docked bar ran under the"})
edit('BrandLabel','',{17:' * The name in the top-left MeeTube brand pill is picked by the'})
swap('AppFont',('MeeTube and MeeTune','MeeTube'))
swap('Haptics',(' (MeeTube and MeeTune)',''))
swap('ListSelection',("a playlist's videos, MeeTune's songs or downloads","a playlist's videos or downloads"))
swap('NowPlayingWidget',(" (MeeTune's widgets drive it too)",''))
swap('AppPages',("MeeTube's and MeeTune's (AppFont","using AppFont (AppFont"),("using AppFont (AppFont; Android 8+)","using AppFont (Android 8+)"),(" MeeTune's bar takes the same settings.",''))
swap('HeadphoneEq',(' (Automix nudges it ~5x/s)',''))
edit('ic_settings_discord.xml','2')
edit('ic_settings_info.xml','2')
swap('ic_mobile_back_arrow.xml',('MeeTube and MeeTune','MeeTube'))
swap('activity_mobile_search.xml',(" (as MeeTune's top bar)",''))
swap(val+'player_glyphs.xml',(", like MeeTune's buttons",''))
swap('widget_quick_actions.xml',('then four places','then three places'))
swap('MobilePlaybackActivity',('not songs, Shorts or a locked player','except in Shorts or when controls are locked'))
swap('VideoLoaderController',('        player.prebuildNextSource(formatInfo, shortsSwipe);','                player.prebuildNextSource(formatInfo, shortsSwipe);'))
edit('THIRD_PARTY_NOTICES.md','64-66')
edit('tools/update_manifest.py','66',{36:r'BRAND = re.compile(r"\bMeeTube\w*")',65:'    # Preserve the brand when translating release notes.'})
edit('docs/discord-presence/README.md','4',{3:'MeeTube can show your current video on Discord, including the title, the channel, the',
 18:'| Application ID | MeeTube ' + chr(96)+'1575206723822682123'+chr(96)+' supplies the artwork and button. |',
 19:'| Playback | Playing a video shows its title. Pausing or closing it clears the status. Seeking and speed changes update the timestamps. |',
 43:'| DiscordPages.java | Settings for video status and sign-in. |'},[('2 Listening, 3 Watching','3 Watching'),('channel or artist','channel'),('Watching or Listening','Watching'),('"watching"|"listening"','"watching"')])
# Remove the music-only callback from each host and the mini-player interface.
for f in ['MobileBrowseActivity','MobileChannelActivity','MobileChannelPostsActivity','MobileChannelUploadsActivity','MobileNotificationsActivity','MobileSearchActivity','MiniPlayerBridge']:
 k=key(f)
 t=data[k].decode()
 a,n=re.subn(r'(?m)^[ \t]*(?:@Override\s+public|/\*\* Refresh the docked video card\. \*/\s+default) void syncMiniCard\(\) \{[^{}]*\}\r?\n', '',t)
 assert n==1,f
 write(k,a)
# Package-specific builds should not offer updates to the combined upstream app.
edit('mobile/build.gradle','173',{172:'        // This standalone build has a different signing key and distribution channel.',174:'        buildConfigField "boolean", "IN_APP_UPDATES", "false"'})
edit('AppShortcuts','3')
# Keep the shared labels and icons, removing only stale commentary and unused imports.
for k,b in list(data.items()):
 if not k.endswith('.java') or orig.get(k)==b:continue
 s=b.decode()
 def needed(m):
  return m[0] if len(re.findall(r'\b'+re.escape(m[1])+r'\b',s))>1 else ''
 s=re.sub(r'(?m)^import [\w.]+\.([A-Z]\w*);\r?\n',needed,s)
 write(k,s)
for k in ('CHANGELOG.md','CHANGELOG.es.md','CHANGELOG.vi.md'):
 # Upstream historical release notes remain available without rewriting their history.
 msg={'CHANGELOG.md':'Earlier upstream releases','CHANGELOG.es.md':'Versiones anteriores del proyecto original','CHANGELOG.vi.md':'Các phiên bản trước của dự án gốc'}[k]
 heading='## 3.7.0 Fuego'
 link='https://github.com/yashoncode/meetube/blob/'+z.comment.decode()+'/'+k
 note={'CHANGELOG.md':'Standalone video edition. The launcher, widgets, player, downloads, settings and statistics now serve MeeTube alone.',
 'CHANGELOG.es.md':'Edición independiente de vídeo de MeeTube.',
 'CHANGELOG.vi.md':'Bản MeeTube độc lập dành cho video.'}[k]
 write(k,'# MeeTube\n\n'+heading+'\n\n'+note+'\n\n['+msg+']('+link+')\n')


data['README.md']=b"""# MeeTube Only

Standalone Android video client based on [MeeTube](https://github.com/yashoncode/meetube/tree/1ddf64d2e3635acea9b80e306a61aae2c5c8b3c1). This edition removes the music app, its launcher, widgets and music-specific downloads. Upstream updates are disabled.

Clone with submodules and use JDK 21. Run `bash gradlew :mobile:assembleStmobileDebug` or select Build APK in Actions. The debug APK can be installed beside the upstream release. Each fresh hosted runner may generate a new debug key.

See LICENSE and THIRD_PARTY_NOTICES.md for licensing and attribution.
"""
for k,b in data.items():
 if k.startswith('.github/workflows/'):continue
 assert 'meetune' not in k.lower() and b'meetune' not in b.lower(), k
 p=Path(k)
 assert not p.is_absolute() and '..' not in p.parts
 p.parent.mkdir(exist_ok=True,parents=True)
 p.write_bytes(b)
print('Prepared',len(data),'files')
