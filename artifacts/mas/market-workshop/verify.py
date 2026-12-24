from pathlib import Path
from playwright.sync_api import sync_playwright


root=Path(__file__).resolve().parent
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="chrome",headless=True)
    page=b.new_page()
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.set_default_timeout(2500)
    page.goto((root/'index.html').as_uri())
    for width in [1280,390]:
        page.set_viewport_size({'width':width,'height':850})
        page.reload()
        click=page.click
        print(errors,page.inner_text('#readout'))
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        click('#choices button:first-child')
        click('#choices button:text-is("124.48")')
        click('#choices button:text-is("132.97")')
        assert page.locator('#zone').count()==1
        page.screenshot(path=str(root/f'apple-{width}.png'),full_page=True)
        click('#next')
        print(page.inner_text('#change'))
        assert '119.22' in page.inner_text('#change')
        assert page.locator('#prior').count()==1
        click('#band')
        assert '123.36' in page.inner_text('#extra')
        page.screenshot(path=str(root/f'revision-{width}.png'),full_page=True)
        click('#jump')
        assert page.input_value('#slider')=='108'
        click('#back')
        assert page.input_value('#slider')=='107'
        page.evaluate("n=150;init()")
        click('#choices button:text-is("119.22")')
        click('#choices button:text-is("116.89")')
        assert 'No common' in page.inner_text('#question')
        click('#maker summary')
        page.select_option('#group','1')
        assert page.evaluate('lo<=hi')
        click('#memo')
        for num in ['2555','2586','921']:
            click('#choices button:text-is("'+num+'")')
        assert '22 points' in page.inner_text('#feedback')
        page.screenshot(path=str(root/f'z3-{width}.png'),full_page=True)
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        for name in ['candles','path','band']:
            click('#'+name)
            click('#'+name)
        page.press('#plot','ArrowLeft')
        assert page.inner_text('#readout').startswith('920')
        click('#stock')
        print(page.evaluate("""()=>{
        let total=0,err=0;
        for(n=60;n<=151;n++){
          example=n===151;if(example)n=150;init();set('band',true);draw();
          let w=$('plot').clientWidth,h=$('plot').clientHeight;
          let all=rows.slice(first),min=Math.floor(Math.min(...all.map(r=>r[3]))),max=Math.ceil(Math.max(...all.map(r=>r[2])));
          let px=i=>8+(i-first+.5)*(w-62)/all.length,py=p=>23+(max-p)*(h-61)/(max-min);
          function check(el,expected){let box=el.getBBox();for(let key in expected){err=Math.max(err,Math.abs(box[key]-expected[key]));total++}}
          for(let line of document.querySelectorAll('[data-bar]')){
            let i=+line.dataset.bar;check(line,{x:px(i),y:py(rows[i][2]),height:py(rows[i][3])-py(rows[i][2])})
          }
          for(let line of document.querySelectorAll('[data-start]')){
            let [a,b,p,q]=legs.find(l=>l[0]===+line.dataset.start);
            check(line,{x:px(a),width:px(b)-px(a),y:py(Math.max(p,q)),height:Math.abs(py(p)-py(q))})
          }
          if(lo<=hi)check($('zone'),{x:px(three[0][0]),y:py(hi),width:px(example?100:three[2][1])-px(three[0][0]),height:py(lo)-py(hi)});
          if(example)break;
        }
        if(err>.001)throw Error(err);return {total,err}
        }"""))
    assert not errors,errors
    b.close()
