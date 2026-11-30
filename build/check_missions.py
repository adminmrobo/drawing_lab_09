# 실전 연습장 미션 판정 점검 (로컬 서버 8765번 필요). 직접 조작하기 전에는 미션이 판정되지 않아야 하고, 조작하면 판정돼야 한다.
import asyncio
from playwright.async_api import async_playwright
async def setr(page,sc,name,v):
    await page.evaluate("([sc,n,v])=>{const e=document.querySelector('#'+sc+' [name=\"'+n+'\"]');if(e.type==='checkbox'){e.checked=v;}else e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}));}",[sc,name,v])
async def done(page,sc): return await page.evaluate("sc=>[...document.querySelectorAll('#'+sc+' .missions li')].map(l=>l.classList.contains('done'))",sc)
ROLES={'hero':[0.4,1,0.8,1.0,0.2],'vopp':[0.6,0,0.2,0,0.8],'vmir':[0.4,1,0.2,0,0.8],'rival':[0.9,1,0.9,1.0,0.1]}
SYM=['거의 같은 머리','부스스','번 두 개가 없어져','화난 얼굴','엑스트라의 머리','다른 작품','그림자만','얼굴과 옷도']
CA=['① 묶음 축을 정면만 보고 매김','① 축 방향을 거꾸로 매김','② 캐릭터 표지를 축처럼 바꿈','② 표정을 고정하지 않음','③ 엑스트라가 군중 중심에서 멂','③ 대립 거리가 최대에 가까움','④ 실루엣 축에 무게를 안 줌','⑤ 한 번에 여러 축이 바뀜']
async def main():
    ok=True
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        page=await b.new_page();await page.route('**/fonts.g*/**',lambda r: r.abort())
        errs=[];page.on("pageerror",lambda e: errs.append(str(e)))
        await page.goto("http://localhost:8765/practice/index.html#casting");await page.wait_for_timeout(800)
        r0=await done(page,'casting');print('casting before',r0);ok&=not any(r0)
        for role,v in ROLES.items():
            await setr(page,'casting','role',role)
            for i,x in enumerate(v): await setr(page,'casting',f'a{i}',x)
        r=await done(page,'casting');print('casting after',r);ok&=all(r)
        await page.click('.tabs button[data-t=darkroom]')
        r0=await done(page,'darkroom');print('darkroom before',r0);ok&=not any(r0)
        for t in ['0.25','0.5','0.75','1','0.5']:
            await setr(page,'darkroom','t',t)
            ans=await page.get_attribute('#darkroom .g1','data-ans');await page.click(f'#darkroom .hopts [data-k={ans}]');await page.wait_for_timeout(100)
        r=await done(page,'darkroom');print('darkroom after',r);ok&=all(r)
        await page.click('.tabs button[data-t=workshop]')
        r0=await done(page,'workshop');print('workshop before',r0);ok&=not any(r0)
        for n,v in dict(fix=True,mk=True,back=True,neg=True,ax='1',n='9',job='sheet').items(): await setr(page,'workshop',n,v)
        await setr(page,'workshop','ax','1')
        await setr(page,'workshop','job','role');await setr(page,'workshop','n','1')
        await setr(page,'workshop','job','scene');await setr(page,'workshop','n','5')
        r=await done(page,'workshop');print('workshop after',r);ok&=all(r)
        pre=await page.text_content('#workshop .g1 pre');print(pre.split('\n')[-2:]);ok&='Change ONLY' in pre
        await page.click('.tabs button[data-t=desk]')
        r0=await done(page,'desk');print('desk before',r0);ok&=not any(r0)
        for _ in range(60):
            sym=await page.text_content('#desk .sym');k=[i for i,s in enumerate(SYM) if s in sym][0]
            await page.click(f"#desk .deskopts button:text-is('{CA[k]}')");await page.wait_for_timeout(500)
        r=await done(page,'desk');print('desk after',r);ok&=all(r)
        print('errors',errs);ok&=not errs
        await b.close()
    print('미션 점검 통과' if ok else '미션 점검 실패')
asyncio.run(main())
