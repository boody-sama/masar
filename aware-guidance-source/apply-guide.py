from pathlib import Path
p=Path('app/src/main/assets/index.html')
s=p.read_text(encoding='utf-8')
css='<link rel="stylesheet" href="aware-guide.css" data-aware-guide="true">'
if 'data-aware-guide="true"' not in s:
    m='<link rel="stylesheet" href="aware-typography.css" data-aware-typography="true">'
    assert s.count(m)==1
    s=s.replace(m,m+'\n'+css,1)
# Help button is part of the global app shell, so it is available from every tab.
if 'aware-help-fab' not in s:
    m='</main>$'+'{nav()}'
    assert s.count(m)==1
    s=s.replace(m,m+'<button class="aware-help-fab" data-guide="help">؟ مساعدة</button>',1)
# Re-open the tour and ask for help from Settings.
if 'aware-guide-settings' not in s:
    m='<section class="card"><div class="card-title">نسخة أندرويد</div>'
    card='<section class="card aware-guide-settings"><div class="card-title">المساعدة والتعلّم</div><p class="item-desc">اسأل مساعد AWARE أو أعد الجولة التعليمية في أي وقت.</p><div class="actions"><button class="btn btn-primary btn-small" data-guide="replay">إعادة الجولة التعليمية</button><button class="btn btn-secondary btn-small" data-guide="help">اسأل المساعد</button></div></section>'
    assert s.count(m)==1
    s=s.replace(m,card+m,1)
state="let data=loadData(),page='today',modal=null,timer=null,timerLeft=60,toastTimer=null,deferredInstallPrompt=null;"
if 'let guideOpen=false' not in s:
    assert s.count(state)==1
    s=s.replace(state,state+'\nlet guideOpen=false,guideIndex=0,helperOpen=false,helperHistory=[];',1)
render="document.getElementById('app').innerHTML=shell(content)+(modal?modalHtml():'');}"
if "(guideOpen?guideHtml():'')" not in s:
    assert s.count(render)==1
    s=s.replace(render,"document.getElementById('app').innerHTML=shell(content)+(modal?modalHtml():'')+(guideOpen?guideHtml():'')+(helperOpen?helperHtml():'');}",1)
js=r'''// AWARE 1.5.0: local help and guided onboarding
const AWARE_TOUR_KEY='aware-first-run-guide-v1';
const guideSteps=[
['today','☀️','شاشة اليوم','هنا تبدأ يومك. اكتب وعدًا واحدًا واضحًا وخطوة صغيرة تقدر تنفذها. وعند الإنجاز سجّل التنفيذ من نفس البطاقة.','ابدأ بوعد بسيط وواقعي.'],
['goals','🎯','أهدافي','سجّل الهدف، وسبب أهميته، وأصغر خطوة يومية تقرّبك منه. ارجع للأهداف وعدّلها كلما احتجت.','قسم الهدف الكبير إلى خطوات صغيرة.'],
['aware','🧠','الوعي بالمحفزات','استخدم وقفة الوعي لتلاحظ المحفز والمزاج والفكرة، ثم اختر بديلًا مفيدًا بدل التصرف التلقائي.','لاحظ ما يحدث دون لوم نفسك.'],
['balance','⚖️','التوازن','قيّم جوانب الجسم والتعلم والعلاقات والإنجاز والراحة من 1 إلى 5. التقييم انعكاس شخصي وليس اختبارًا.','استخدم النتيجة لتعرف أين تحتاج اهتمامًا.'],
['progress','📈','تقدمك','راجع ملخص الأيام السبعة والوعود والوعي والتوازن لتلاحظ الاستمرارية والتغيّر بمرور الوقت.','اهتم بالاتجاه العام وليس بيوم واحد.'],
['settings','⚙️','الإعدادات والنسخ الاحتياطي','من علامة الترس يمكنك تعديل بياناتك وتصدير نسخة JSON أو استعادتها. احتفظ بنسخة خارج الهاتف.','صدّر نسخة احتياطية دوريًا.']
];
function guideHtml(){const x=guideSteps[guideIndex];return '<div class="aware-guide-back"><section class="aware-guide-panel" role="dialog" aria-modal="true"><div class="aware-guide-top"><b>AWARE · دليل البداية</b><span>الخطوة '+(guideIndex+1)+' من '+guideSteps.length+'</span></div><div class="aware-guide-progress"><i style="width:'+((guideIndex+1)/guideSteps.length*100)+'%"></i></div><div class="aware-guide-icon">'+x[1]+'</div><h2>'+x[2]+'</h2><p>'+x[3]+'</p><div class="aware-guide-tip">'+x[4]+'</div><div class="aware-guide-actions">'+(guideIndex?'<button data-guide="back">السابق</button>':'')+'<button class="primary" data-guide="next">'+(guideIndex===guideSteps.length-1?'ابدأ استخدام AWARE':'التالي')+'</button><button class="skip" data-guide="skip">تخطي</button></div></section></div>';}
function helperHtml(){let rows=helperHistory.map(x=>'<div class="aware-chat '+x[0]+'">'+esc(x[1])+(x[2]?'<button data-guide-page="'+x[2]+'">افتح القسم</button>':'')+'</div>').join('');return '<div class="aware-chat-back" data-guide="backdrop"><section class="aware-chat-panel" role="dialog" aria-modal="true"><header><div><b>AWARE ASSISTANT</b><small>مساعد إرشادي يعمل بدون إنترنت</small></div><button data-guide="close">×</button></header><div class="aware-chat-list" id="aware-chat-list">'+rows+'</div><div class="aware-chat-quick"><button data-guide-question="إزاي أضيف هدف جديد؟">إضافة هدف</button><button data-guide-question="إزاي أسجل وعد اليوم؟">وعد اليوم</button><button data-guide-question="إزاي أشوف تقدمي؟">التقدم</button><button data-guide-question="إزاي أعمل نسخة احتياطية؟">النسخ الاحتياطي</button></div><form id="aware-helper-form"><input name="question" maxlength="240" placeholder="اسأل عن أي جزء في التطبيق..." required><button class="primary">إرسال</button></form></section></div>';}
function guideAnswer(q){q=String(q||'').toLowerCase().replace(/[أإآ]/g,'ا').replace(/ى/g,'ي');const has=(...w)=>w.some(x=>q.includes(x));if(has('نسخه','باك','backup','استعيد','استرجع'))return ['افتح الإعدادات من علامة الترس، ثم اختر «تصدير نسخة احتياطية». للاستعادة اختر «استعادة نسخة» وحدد ملف JSON الذي حفظته. احتفظ بنسخة خارج الهاتف.','settings'];if(has('هدف','اهدافي'))return ['افتح «أهدافي» من الشريط السفلي، اكتب اسم الهدف وسبب أهميته وأصغر خطوة يومية، ثم اضغط إضافة الهدف.','goals'];if(has('وعد','خطوه اليوم'))return ['من شاشة «اليوم» اضغط «اكتب وعدك لليوم»، واكتب خطوة واحدة محددة ثم ثبّت الوعد. عند التنفيذ اضغط «تم التنفيذ».','today'];if(has('تعثر','معملتش','لم انفذ','فشلت'))return ['من بطاقة وعدك في شاشة اليوم افتح مراجعة عدم التنفيذ وسجّل السبب بهدوء لتتعلم منه، بدون جلد للذات.','today'];if(has('وعي','محفز','وقفة','مزاج'))return ['افتح «وعي»، وابدأ وقفة الـ60 ثانية، ثم لاحظ المحفز والمزاج وسجّل البديل المفيد.','aware'];if(has('توازن','الجسم','العلاقات','راحه'))return ['افتح «توازني» وقيّم الجوانب الخمسة من 1 إلى 5. التقييم للملاحظة الشخصية وليس للتشخيص.','balance'];if(has('تقدم','احصائيات','اسبوع','انجاز'))return ['افتح «تقدمي» لمراجعة ملخص آخر 7 أيام والوعود المنفذة ووقفات الوعي ومتوسط التوازن.','progress'];if(has('اعدادات','اسم','شخص المساءله'))return ['افتح علامة الترس أعلى الشاشة. ستجد بياناتك الشخصية والخصوصية والنسخ الاحتياطي.','settings'];return ['أقدر أشرح شاشة اليوم، الأهداف، الوعي، التوازن، التقدم، والإعدادات. اكتب اسم القسم أو مشكلتك بشكل أبسط. أنا مساعد إرشادي محلي، وليست هذه محادثة ذكاء اصطناعي عامة.',null];}
function askGuide(q){q=String(q||'').trim();if(!q)return;helperHistory.push(['user',q,null]);const a=guideAnswer(q);helperHistory.push(['bot',a[0],a[1]]);render();const box=document.getElementById('aware-chat-list');if(box)box.scrollTop=box.scrollHeight;}
function openGuideHelp(){helperOpen=true;if(!helperHistory.length)helperHistory.push(['bot','أهلًا بيك! اسألني عن أي ميزة في AWARE أو اختار سؤالًا سريعًا.',null]);render();}
function endGuide(){guideOpen=false;page='today';try{localStorage.setItem(AWARE_TOUR_KEY,'1');}catch(e){}render();}
document.addEventListener('click',function(e){const b=e.target.closest('[data-guide]');if(b){const a=b.dataset.guide;if(a==='help'){openGuideHelp();return;}if(a==='close'||(a==='backdrop'&&e.target===b)){helperOpen=false;render();return;}if(a==='replay'){helperOpen=false;guideOpen=true;guideIndex=0;page='today';render();return;}if(a==='next'){if(guideIndex<guideSteps.length-1){guideIndex++;page=guideSteps[guideIndex][0];render();}else endGuide();return;}if(a==='back'){if(guideOpen&&guideIndex>0){guideIndex--;page=guideSteps[guideIndex][0];render();}else if(helperOpen){helperOpen=false;render();}return;}if(a==='skip'){endGuide();return;}}const q=e.target.closest('[data-guide-question]');if(q){askGuide(q.dataset.guideQuestion);return;}const jump=e.target.closest('[data-guide-page]');if(jump){page=jump.dataset.guidePage;helperOpen=false;render();window.scrollTo(0,0);}});
document.addEventListener('submit',function(e){if(e.target.id!=='aware-helper-form')return;e.preventDefault();const el=e.target.querySelector('[name="question"]');askGuide(el?el.value:'');});
'''
end="render();\n})();\n</script>"
assert s.count(end)==1
start="render();\ntry{if(localStorage.getItem(AWARE_TOUR_KEY)!=='1'){setTimeout(function(){if(!guideOpen&&!helperOpen){guideOpen=true;guideIndex=0;page=guideSteps[0][0];render();}},700);}}catch(e){}\n})();\n</script>"
s=s.replace(end,js+'\n'+start,1)
p.write_text(s,encoding='utf-8')
print('Applied compact AWARE help and tutorial injection')
