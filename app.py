import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Solar System", page_icon="🪐", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
    #MainMenu, footer, header, [data-testid="stToolbar"], [data-testid="stDecoration"], [data-testid="stStatusWidget"] {display:none!important}
    .stApp {background:#000}
    .block-container {padding:0!important; max-width:100%!important}
    [data-testid="stVerticalBlock"] {gap:0!important}
    iframe {height:100vh!important; width:100%!important; border:0!important; display:block}
    </style>
    """,
    unsafe_allow_html=True,
)

SOLAR_HTML = r"""<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<style>html,body{margin:0;height:100%;background:#000;overflow:hidden;touch-action:none}canvas{display:block;width:100%;height:100%}
#ld{position:fixed;inset:0;background:#000;display:grid;place-items:center;transition:opacity 1.6s;z-index:5}#ld i{width:46px;height:46px;border-radius:50%;border:3px solid #ffffff22;border-top-color:#ffb347;animation:s 1s linear infinite}@keyframes s{to{transform:rotate(360deg)}}
#ld.h{opacity:0;pointer-events:none}</style></head><body><div id="ld"><i></i></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
(async function(){
const T=THREE,TAU=Math.PI*2,clamp=(v,a,b)=>v<a?a:v>b?b:v,rnd=(a,b)=>a+Math.random()*(b-a);
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'});
R.setPixelRatio(Math.min(devicePixelRatio||1,2));R.setSize(innerWidth,innerHeight);R.outputEncoding=T.sRGBEncoding;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.2;
document.body.appendChild(R.domElement);
const scene=new T.Scene();scene.background=new T.Color(0x000002);
const cam=new T.PerspectiveCamera(50,innerWidth/innerHeight,.1,4000);
const ANI=R.capabilities.getMaxAnisotropy?R.capabilities.getMaxAnisotropy():1;
const yield_=()=>new Promise(r=>setTimeout(r,0));
// ---------- noise ----------
const h3=(x,y,z)=>{let n=(Math.imul(x|0,374761393)+Math.imul(y|0,668265263)+Math.imul(z|0,1274126177))|0;n=Math.imul(n^(n>>>13),1274126177);n^=n>>>16;return(n>>>0)/4294967296};
const L=(a,b,t)=>a+(b-a)*t;
function vn(x,y,z){const xi=Math.floor(x),yi=Math.floor(y),zi=Math.floor(z),xf=x-xi,yf=y-yi,zf=z-zi,u=xf*xf*(3-2*xf),v=yf*yf*(3-2*yf),w=zf*zf*(3-2*zf);
 return L(L(L(h3(xi,yi,zi),h3(xi+1,yi,zi),u),L(h3(xi,yi+1,zi),h3(xi+1,yi+1,zi),u),v),L(L(h3(xi,yi,zi+1),h3(xi+1,yi,zi+1),u),L(h3(xi,yi+1,zi+1),h3(xi+1,yi+1,zi+1),u),v),w)}
function fbm(x,y,z,o){let v=0,a=.5;o=o||5;for(let i=0;i<o;i++){v+=a*vn(x,y,z);x*=2.03;y*=2.03;z*=2.03;a*=.5}return v}
const mx=(a,b,t)=>{t=clamp(t,0,1);return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]};
function mkTex(w,h,fn,alpha){
 const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d'),im=x.createImageData(w,h),d=im.data;
 let bc=null,bd=null,sc=null,sd=null,bm=null,sm=null;
 for(let j=0;j<h;j++){const lat=(j/(h-1)-.5)*Math.PI,cl=Math.cos(lat),sl=Math.sin(lat);
  for(let i=0;i<w;i++){const lon=i/w*TAU,o=fn(cl*Math.cos(lon),sl,cl*Math.sin(lon),i/w,j/h),k=(j*w+i)*4;
   d[k]=o[0];d[k+1]=o[1];d[k+2]=o[2];d[k+3]=alpha?o[3]:255;
   if(!alpha&&o.length>3){if(!bc){bc=document.createElement('canvas');bc.width=w;bc.height=h;bm=bc.getContext('2d');bd=bm.createImageData(w,h)}bd.data[k]=bd.data[k+1]=bd.data[k+2]=o[3];bd.data[k+3]=255;
    if(o.length>4){if(!sc){sc=document.createElement('canvas');sc.width=w;sc.height=h;sm=sc.getContext('2d');sd=sm.createImageData(w,h)}sd.data[k]=sd.data[k+1]=sd.data[k+2]=o[4];sd.data[k+3]=255}}}}
 x.putImageData(im,0,0);if(bm)bm.putImageData(bd,0,0);if(sm)sm.putImageData(sd,0,0);
 const ct=cv=>{const t=new T.CanvasTexture(cv);t.anisotropy=ANI;return t};
 const map=ct(c);map.encoding=T.sRGBEncoding;return{map,bump:bc?ct(bc):null,spec:sc?ct(sc):null,canvas:c,ctx:x};
}
function craters(ctx,w,h,n,rmin,rmax,dark){for(let i=0;i<n;i++){const x=Math.random()*w,y=h*.08+Math.random()*h*.84,r=rmin+Math.pow(Math.random(),3)*(rmax-rmin);
 for(const ox of[-w,0,w]){const g=ctx.createRadialGradient(x+ox,y,r*.1,x+ox,y,r);g.addColorStop(0,'rgba(0,0,0,'+dark+')');g.addColorStop(.8,'rgba(0,0,0,'+dark*.45+')');g.addColorStop(.92,'rgba(255,255,255,'+dark*.5+')');g.addColorStop(1,'rgba(0,0,0,0)');ctx.fillStyle=g;ctx.beginPath();ctx.arc(x+ox,y,r,0,TAU);ctx.fill()}}}
function glowTex(stops,size){const c=document.createElement('canvas');c.width=c.height=size||256;const x=c.getContext('2d'),g=x.createRadialGradient(c.width/2,c.width/2,0,c.width/2,c.width/2,c.width/2);stops.forEach(s=>g.addColorStop(s[0],s[1]));x.fillStyle=g;x.fillRect(0,0,c.width,c.width);const t=new T.CanvasTexture(c);return t}
// ---------- lights ----------
scene.add(new T.AmbientLight(0x334466,.55));
const sunLight=new T.PointLight(0xfff0d8,2.6,0,0);scene.add(sunLight);
// ---------- background ----------
(function(){const c=document.createElement('canvas');c.width=2048;c.height=1024;const x=c.getContext('2d');x.fillStyle='#01010a';x.fillRect(0,0,2048,1024);
 const blobs=[['rgba(90,50,200,.20)',420,300],['rgba(30,110,255,.18)',1400,260],['rgba(255,60,150,.12)',980,640],['rgba(20,200,190,.10)',200,720],['rgba(140,80,255,.14)',1750,700],['rgba(255,150,80,.07)',1100,150]];
 blobs.forEach(b=>{const g=x.createRadialGradient(b[1],b[2],10,b[1],b[2],420);g.addColorStop(0,b[0]);g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,2048,1024)});
 const mw=x.createLinearGradient(0,330,2048,700);mw.addColorStop(0,'rgba(0,0,0,0)');mw.addColorStop(.5,'rgba(200,210,255,.17)');mw.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=mw;x.fillRect(0,0,2048,1024);
 for(let i=0;i<5200;i++){const m=Math.abs(Math.sin(i))<.5;x.fillStyle='rgba(255,255,255,'+Math.random()*(m?.9:.5)+')';x.fillRect(Math.random()*2048,Math.random()*1024,Math.random()*1.7,Math.random()*1.7)}
 const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;const m=new T.Mesh(new T.SphereGeometry(1800,48,32),new T.MeshBasicMaterial({map:t,side:T.BackSide,depthWrite:false,fog:false}));m.rotation.z=.4;scene.add(m);
 const sp=[],sc=[];for(let i=0;i<7000;i++){const r=900+Math.random()*700,a=Math.random()*TAU,b=Math.acos(2*Math.random()-1);sp.push(r*Math.sin(b)*Math.cos(a),r*Math.cos(b),r*Math.sin(b)*Math.sin(a));const q=Math.random(),cc=q<.18?[1,.78,.58]:q<.38?[.65,.78,1]:[1,1,1],br=.45+Math.random()*.55;sc.push(cc[0]*br,cc[1]*br,cc[2]*br)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(sp,3));g.setAttribute('color',new T.Float32BufferAttribute(sc,3));scene.add(new T.Points(g,new T.PointsMaterial({size:2.1,vertexColors:true,sizeAttenuation:false,transparent:true,opacity:.95,depthWrite:false})))})();
// ---------- sun ----------
const sunMat=new T.ShaderMaterial({uniforms:{t:{value:0}},vertexShader:'varying vec3 vP;varying vec3 vN;void main(){vP=position;vN=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
 fragmentShader:'uniform float t;varying vec3 vP;varying vec3 vN;float hs(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float ns(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(hs(i),hs(i+vec3(1,0,0)),f.x),mix(hs(i+vec3(0,1,0)),hs(i+vec3(1,1,0)),f.x),f.y),mix(mix(hs(i+vec3(0,0,1)),hs(i+vec3(1,0,1)),f.x),mix(hs(i+vec3(0,1,1)),hs(i+vec3(1,1,1)),f.x),f.y),f.z);}float fb(vec3 p){float v=0.,a=.5;for(int i=0;i<6;i++){v+=a*ns(p);p*=2.03;a*=.5;}return v;}'+
 'void main(){vec3 p=normalize(vP)*2.6;float n=fb(p+vec3(0.,t*.06,0.));float n2=fb(p*2.4+vec3(t*.12,n*1.5,0.));float m=n*.75+n2*.55;vec3 c=mix(vec3(.62,.07,0.),vec3(1.,.55,.05),smoothstep(.25,.7,m));c=mix(c,vec3(1.,.9,.45),smoothstep(.6,1.,m));c+=pow(n2,3.)*vec3(1.,.8,.4)*1.3;float spots=1.-smoothstep(.1,.2,fb(p*1.3+vec3(7.,t*.01,3.)));c*=1.-spots*.55;float limb=pow(max(dot(normalize(vN),vec3(0.,0.,1.)),0.),.55);c*=.55+.85*limb;gl_FragColor=vec4(c*1.25,1.);}'});
const SUN_R=7;const sun=new T.Mesh(new T.SphereGeometry(SUN_R,96,64),sunMat);scene.add(sun);
const mkGlow=(tex,s,op)=>{const sp=new T.Sprite(new T.SpriteMaterial({map:tex,blending:T.AdditiveBlending,transparent:true,depthWrite:false,opacity:op}));sp.scale.set(s,s,1);scene.add(sp);return sp};
mkGlow(glowTex([[0,'rgba(255,220,150,.9)'],[.18,'rgba(255,150,40,.55)'],[.5,'rgba(255,90,10,.14)'],[1,'rgba(255,60,0,0)']]),62,1);
mkGlow(glowTex([[0,'rgba(255,255,255,.55)'],[.25,'rgba(255,230,170,.25)'],[1,'rgba(255,200,100,0)']]),26,1);
const rays=(function(){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.translate(256,256);for(let i=0;i<36;i++){x.rotate(TAU/36);const g=x.createLinearGradient(0,0,0,250);g.addColorStop(0,'rgba(255,200,110,.5)');g.addColorStop(1,'rgba(255,160,60,0)');x.fillStyle=g;x.beginPath();x.moveTo(-3,0);x.lineTo(0,250*(.45+Math.random()*.55));x.lineTo(3,0);x.fill()}return mkGlow(new T.CanvasTexture(c),95,.5)})();
// ---------- atmosphere ----------
const AV='varying vec3 vN;void main(){vN=normalize(normalMatrix*normal);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}';
const AF='varying vec3 vN;uniform vec3 c;uniform float p;void main(){float i=pow(max(0.,.78-dot(vN,vec3(0.,0.,1.))),p);gl_FragColor=vec4(c*i*2.,i);}';
const atmo=(r,col,p)=>new T.Mesh(new T.SphereGeometry(r,64,48),new T.ShaderMaterial({uniforms:{c:{value:new T.Color(col)},p:{value:p||3}},vertexShader:AV,fragmentShader:AF,side:T.BackSide,blending:T.AdditiveBlending,transparent:true,depthWrite:false}));
// ---------- texture recipes ----------
const TX={
 mercury:()=>{const t=mkTex(512,256,(x,y,z)=>{const n=fbm(x*3,y*3,z*3,6),c=mx([70,66,62],[170,160,148],n*1.3);return[c[0],c[1],c[2],n*255]});craters(t.ctx,512,256,170,2,20,.5);t.map.needsUpdate=true;return t},
 venus:()=>mkTex(512,256,(x,y,z)=>{const w=fbm(x*2,y*4,z*2,4),n=fbm(x*3+w*2,y*6+w,z*3+w*2,6),c=mx([190,140,70],[250,225,170],n*1.4);return[c[0],c[1],c[2],n*200]}),
 earth:()=>mkTex(768,384,(x,y,z)=>{const h=fbm(x*2.3+3,y*2.3,z*2.3,5),ice=Math.abs(y)>.87+fbm(x*6,y*6,z*6,3)*.06;
  if(ice)return[240,246,252,200,60];
  if(h<.5){const d=(h-.22)/.28;return[...mx([5,22,68],[24,98,168],d),30,255]}
  const t=(h-.5)/.5,dry=fbm(x*3.1,y*3.1,z*3.1,4),lat=Math.abs(y);let c=mx([36,108,44],[168,142,78],lat<.4?dry*1.5-.2:dry*.5);if(lat>.62)c=mx(c,[110,120,100],(lat-.62)*2.5);if(t>.5)c=mx(c,[118,98,84],(t-.5)*2);if(t>.78)c=mx(c,[250,250,252],(t-.78)*4.5);return[...c,90+t*165,10]}),
 mars:()=>{const t=mkTex(512,256,(x,y,z)=>{const n=fbm(x*3,y*3,z*3,6),m=fbm(x*1.5+9,y*1.5,z*1.5,4);let c=mx([120,50,28],[212,122,70],n*1.4);c=mx(c,[70,34,26],clamp((m-.55)*3,0,.7));if(Math.abs(y)>.9)c=mx(c,[245,245,250],(Math.abs(y)-.9)*12);return[c[0],c[1],c[2],n*255]});craters(t.ctx,512,256,60,2,14,.35);t.map.needsUpdate=true;return t},
 jupiter:()=>{const t=mkTex(768,384,(x,y,z)=>{const w=fbm(x*3,y*14,z*3,5)-.5,b=Math.sin((y+w*.22)*34)*.5+.5,n=fbm(x*6,y*30+w*8,z*6,5);let c=mx([196,150,108],[245,228,198],b);c=mx(c,[150,90,58],clamp((.5-b)*1.2+n*.5-.2,0,.7));c=mx(c,[255,245,225],clamp((n-.6)*2,0,.4));return[c[0],c[1],c[2],128]});
  const x=t.ctx;x.save();x.translate(570,248);const g=x.createRadialGradient(0,0,2,0,0,40);g.addColorStop(0,'rgba(170,50,30,.95)');g.addColorStop(.6,'rgba(205,95,60,.75)');g.addColorStop(1,'rgba(220,150,110,0)');x.fillStyle=g;x.scale(1.7,1);x.beginPath();x.arc(0,0,40,0,TAU);x.fill();x.restore();t.map.needsUpdate=true;return t},
 saturn:()=>mkTex(512,256,(x,y,z)=>{const w=fbm(x*2,y*10,z*2,4)-.5,b=Math.sin((y+w*.1)*24)*.5+.5,c=mx([205,178,128],[240,222,178],b*.8+fbm(x*4,y*22,z*4,3)*.4);return[c[0],c[1],c[2],128]}),
 uranus:()=>mkTex(384,192,(x,y,z)=>{const b=Math.sin(y*12+fbm(x*2,y*2,z*2,3)*2)*.5+.5,c=mx([120,205,215],[170,236,240],b*.7+fbm(x*3,y*3,z*3,3)*.3);return[c[0],c[1],c[2],128]}),
 neptune:()=>{const t=mkTex(512,256,(x,y,z)=>{const w=fbm(x*3,y*8,z*3,4)-.5,b=Math.sin((y+w*.2)*18)*.5+.5,c=mx([24,52,170],[70,120,240],b*.6+fbm(x*5,y*10,z*5,4)*.5);return[c[0],c[1],c[2],128]});const x=t.ctx;x.fillStyle='rgba(10,20,90,.55)';x.beginPath();x.ellipse(200,165,24,12,0,0,TAU);x.fill();t.map.needsUpdate=true;return t},
 pluto:()=>{const t=mkTex(384,192,(x,y,z)=>{const n=fbm(x*3,y*3,z*3,6),c=mx([112,82,62],[214,190,160],n*1.4);return[c[0],c[1],c[2],n*255]});craters(t.ctx,384,192,30,2,10,.3);t.map.needsUpdate=true;return t},
 moon:()=>{const t=mkTex(256,128,(x,y,z)=>{const n=fbm(x*3,y*3,z*3,6),c=mx([90,90,92],[200,198,194],n*1.4);return[c[0],c[1],c[2],n*255]});craters(t.ctx,256,128,90,1.5,11,.5);t.map.needsUpdate=true;return t}
};
const clouds=()=>mkTex(512,256,(x,y,z)=>{const w=fbm(x*2,y*3,z*2,3),n=fbm(x*3+w*2,y*5+w,z*3+w*2,6),a=clamp((n-.48)*5,0,1)*235;return[255,255,255,a]},true);
// ---------- bodies ----------
const sys=[];const orbitsGroup=new T.Group();scene.add(orbitsGroup);
function kepler(M,e){let E=M;for(let k=0;k<5;k++)E-=(E-e*Math.sin(E)-M)/(1-e*Math.cos(E));return E}
function mkOrbit(a,e,inc,om,col,op){const b=a*Math.sqrt(1-e*e),pts=[];for(let i=0;i<=360;i++){const E=i/360*TAU;pts.push(new T.Vector3(a*(Math.cos(E)-e),0,b*Math.sin(E)))}
 const g=new T.BufferGeometry().setFromPoints(pts),l=new T.Line(g,new T.LineBasicMaterial({color:col,transparent:true,opacity:op||.3,depthWrite:false}));
 const og=new T.Group();og.rotation.order='YXZ';og.rotation.set(inc*Math.PI/180,om,0);og.add(l);orbitsGroup.add(og);return og}
function addBody(o){
 const og=mkOrbit(o.a,o.e,o.i,o.om||0,o.lc||0x8899bb,o.lo),pivot=new T.Group(),tilt=new T.Group();og.add(pivot);pivot.add(tilt);tilt.rotation.z=o.tilt||0;
 const geo=new T.SphereGeometry(o.r,o.seg||64,o.seg?o.seg*.75:48),t=o.tex,
 mat=new T.MeshPhongMaterial({map:t.map,bumpMap:t.bump||null,bumpScale:o.bs||.6,specularMap:t.spec||null,specular:new T.Color(o.spec||0x111111),shininess:o.sh||8});
 const mesh=new T.Mesh(geo,mat);tilt.add(mesh);
 const body={o,og,pivot,tilt,mesh,M:Math.random()*TAU,n:TAU/(26*Math.pow(o.T,.62)),b:o.a*Math.sqrt(1-o.e*o.e),spin:o.spin,moons:[]};
 if(o.atm)mesh.add(atmo(o.r*1.14,o.atm,o.ap));
 if(o.clouds){const cm=new T.Mesh(new T.SphereGeometry(o.r*1.012,64,48),new T.MeshPhongMaterial({map:o.clouds.map,transparent:true,depthWrite:false,shininess:0}));mesh.add(cm);body.cloud=cm}
 (o.moons||[]).forEach(m=>{const mp=new T.Group(),mg=new T.Group();mg.rotation.x=(m.i||0)*Math.PI/180;pivot.add(mg);mg.add(mp);
  const mm=new T.Mesh(new T.SphereGeometry(m.r,32,24),new T.MeshPhongMaterial({map:m.tex.map,bumpMap:m.tex.bump,bumpScale:.5,color:m.c||0xffffff,shininess:4}));mp.add(mm);mm.position.x=m.a;
  const ring=new T.LineLoop(new T.BufferGeometry().setFromPoints(Array.from({length:97},(_,k)=>new T.Vector3(Math.cos(k/96*TAU)*m.a,0,Math.sin(k/96*TAU)*m.a))),new T.LineBasicMaterial({color:0x667799,transparent:true,opacity:.14}));mg.add(ring);
  body.moons.push({mp,mm,s:m.s,dir:m.dir||1})});
 if(o.ring){const rg=new T.RingGeometry(o.r*o.ring[0],o.r*o.ring[1],160,1),p=rg.attributes.position,uv=rg.attributes.uv;for(let i=0;i<p.count;i++){uv.setXY(i,(Math.hypot(p.getX(i),p.getY(i))-o.r*o.ring[0])/(o.r*(o.ring[1]-o.ring[0])),.5)}
  const rm=new T.Mesh(rg,new T.MeshBasicMaterial({map:o.ringTex,side:T.DoubleSide,transparent:true,depthWrite:false,color:o.ringCol||0xffffff}));rm.rotation.x=Math.PI/2;tilt.add(rm)}
 sys.push(body);return body}
function ringTex(kind){const c=document.createElement('canvas');c.width=1024;c.height=2;const x=c.getContext('2d');
 for(let i=0;i<1024;i++){const u=i/1024;let a=0,col=[210,190,150];
  if(kind==='saturn'){a=u<.08?.12:u<.3?.35+.25*Math.sin(u*90):u<.34?.03:u<.62?.78+.2*Math.sin(u*160):u<.66?.08:u<.95?.55+.25*Math.sin(u*200):.12;a*=.75+.25*Math.sin(u*700)*Math.sin(u*53);col=u<.34?[150,132,108]:[222+30*Math.sin(u*60),198+22*Math.sin(u*60),150]}
  else{a=Math.abs(Math.sin(u*22))>.96?.38:.05;col=[170,200,210]}
  x.fillStyle='rgba('+col.map(Math.round).join(',')+','+clamp(a,0,1)+')';x.fillRect(i,0,1,2)}
 const t=new T.CanvasTexture(c);t.encoding=T.sRGBEncoding;return t}
// ---------- build (progressively, so the page stays alive) ----------
const moonTex=TX.moon();await yield_();
const defs=[
 ()=>({a:15,e:.206,i:7,om:.8,T:.24,r:.55,tilt:.03,spin:.6,tex:TX.mercury(),lc:0x998877}),
 ()=>({a:21,e:.007,i:3.4,om:1.9,T:.615,r:1.0,tilt:3.09,spin:-.25,tex:TX.venus(),atm:0xffcc88,ap:2.6,lc:0xddaa66,sh:4}),
 ()=>{const t=TX.earth();return{a:29,e:.017,i:0,om:0,T:1,r:1.08,tilt:.41,spin:2.2,tex:t,atm:0x4aa3ff,ap:3.2,clouds:clouds(),bs:.9,spec:0x7799bb,sh:42,lc:0x4aa3ff,lo:.4,moons:[{a:2.5,r:.3,tex:moonTex,s:2.6,i:5}]}},
 ()=>({a:38,e:.093,i:1.85,om:.9,T:1.88,r:.62,tilt:.44,spin:2.1,tex:TX.mars(),atm:0xff8f5a,ap:4,bs:1.1,lc:0xcc6644,moons:[{a:1.2,r:.09,tex:moonTex,s:5,c:0xaa9988},{a:1.9,r:.07,tex:moonTex,s:3.4,c:0x998877}]}),
 ()=>({a:64,e:.049,i:1.3,om:1.7,T:11.86,r:3.5,tilt:.05,spin:4.6,tex:TX.jupiter(),atm:0xffd9a8,ap:4,lc:0xd9a066,moons:[{a:5.4,r:.28,tex:moonTex,s:3.4,c:0xffe08a},{a:6.5,r:.25,tex:moonTex,s:2.4,c:0xe8f2ff,i:1},{a:7.8,r:.4,tex:moonTex,s:1.6,c:0xb9aa9a,i:2},{a:9.4,r:.36,tex:moonTex,s:1.0,c:0x7d7468,i:3}]}),
 ()=>({a:92,e:.057,i:2.5,om:.2,T:29.5,r:3.0,tilt:.47,spin:4.2,tex:TX.saturn(),atm:0xffe3a8,ap:4.5,ring:[1.25,2.35],ringTex:ringTex('saturn'),lc:0xd8c08a,moons:[{a:5.5,r:.3,tex:moonTex,s:1.5,c:0xffcf8a},{a:7.2,r:.18,tex:moonTex,s:2.4,c:0xcfd0d6,i:2},{a:8.6,r:.12,tex:moonTex,s:.9,c:0xaaaaaa,i:12}]}),
 ()=>({a:118,e:.046,i:.77,om:2.6,T:84,r:1.75,tilt:1.7,spin:-2.6,tex:TX.uranus(),atm:0x9ff3ff,ap:3.6,ring:[1.55,1.95],ringTex:ringTex('uranus'),lc:0x7fd6e0,moons:[{a:3.0,r:.14,tex:moonTex,s:2.8,c:0xcccccc},{a:3.9,r:.15,tex:moonTex,s:2,c:0xaabbcc}]}),
 ()=>({a:142,e:.009,i:1.77,om:3.4,T:165,r:1.7,tilt:.49,spin:2.8,tex:TX.neptune(),atm:0x4f7cff,ap:3.2,lc:0x4466ee,moons:[{a:3.2,r:.18,tex:moonTex,s:2.1,c:0xffd9e0,i:20,dir:-1}]}),
 ()=>({a:168,e:.25,i:17,om:.6,T:248,r:.36,tilt:2.1,spin:.4,tex:TX.pluto(),lc:0x9a8068,lo:.25})
];
for(const d of defs){addBody(d());await yield_()}
// ---------- asteroid belt (thousands of rocks) ----------
const belt=new T.Group();scene.add(belt);
(function(){const N=3200,g=new T.IcosahedronGeometry(1,1),m=new T.MeshPhongMaterial({color:0x8a7d70,shininess:3,flatShading:true}),im=new T.InstancedMesh(g,m,N),d=new T.Object3D();
 for(let i=0;i<N;i++){const a=rnd(0,TAU),r=44+Math.pow(Math.random(),.9)*14+rnd(-1,1);d.position.set(Math.cos(a)*r,rnd(-1.1,1.1)*(.4+Math.random()),Math.sin(a)*r);const s=.05+Math.pow(Math.random(),4)*.34;d.scale.set(s*rnd(.7,1.3),s*rnd(.6,1.1),s*rnd(.7,1.3));d.rotation.set(rnd(0,TAU),rnd(0,TAU),rnd(0,TAU));d.updateMatrix();im.setMatrixAt(i,d.matrix)}
 im.instanceMatrix.needsUpdate=true;belt.add(im)})();
// ---------- Kuiper belt ----------
const kuiper=(function(){const p=[],c=[];for(let i=0;i<5200;i++){const a=rnd(0,TAU),r=rnd(185,265),y=(Math.random()-.5)*r*.07;p.push(Math.cos(a)*r,y,Math.sin(a)*r);const b=.35+Math.random()*.5;c.push(b*.8,b*.85,b)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));const pts=new T.Points(g,new T.PointsMaterial({size:1.2,vertexColors:true,sizeAttenuation:false,transparent:true,opacity:.7,depthWrite:false}));scene.add(pts);return pts})();
// ---------- comet ----------
const comet=(function(){const o={a:150,e:.88,inc:28,om:1.2},og=mkOrbit(o.a,o.e,o.inc,o.om,0x66ccff,.16),pv=new T.Group();og.add(pv);
 const nuc=new T.Mesh(new T.IcosahedronGeometry(.45,2),new T.MeshPhongMaterial({color:0x9aa3ad,shininess:2}));pv.add(nuc);pv.add(mkGlowLocal());
 function mkGlowLocal(){const s=new T.Sprite(new T.SpriteMaterial({map:glowTex([[0,'rgba(190,235,255,.9)'],[.3,'rgba(120,200,255,.35)'],[1,'rgba(80,160,255,0)']]),blending:T.AdditiveBlending,transparent:true,depthWrite:false}));s.scale.set(7,7,1);return s}
 const N=420,pos=new Float32Array(N*3),col=new Float32Array(N*3),geo=new T.BufferGeometry();geo.setAttribute('position',new T.BufferAttribute(pos,3));geo.setAttribute('color',new T.BufferAttribute(col,3));
 const tail=new T.Points(geo,new T.PointsMaterial({size:2.4,vertexColors:true,sizeAttenuation:false,transparent:true,blending:T.AdditiveBlending,depthWrite:false}));tail.frustumCulled=false;scene.add(tail);
 return{o,og,pv,tail,pos,col,N,M:2.2,b:o.a*Math.sqrt(1-o.e*o.e),n:TAU/(26*Math.pow(120,.62)*1.0)*3}})();
// ---------- camera control ----------
let az=.7,pol=1.12,rad=330,tAz=az,tPol=pol,tRad=rad,idle=9;const ptrs=new Map();let pd=0;const dom=R.domElement;
dom.addEventListener('pointerdown',e=>{try{dom.setPointerCapture(e.pointerId)}catch(_){}ptrs.set(e.pointerId,{x:e.clientX,y:e.clientY});idle=0;if(ptrs.size===2){const [a,b]=[...ptrs.values()];pd=Math.hypot(a.x-b.x,a.y-b.y)}});
dom.addEventListener('pointermove',e=>{const p=ptrs.get(e.pointerId);if(!p)return;idle=0;
 if(ptrs.size===1){tAz-=(e.clientX-p.x)*.0055;tPol=clamp(tPol-(e.clientY-p.y)*.0055,.12,Math.PI-.12)}
 p.x=e.clientX;p.y=e.clientY;
 if(ptrs.size===2){const [a,b]=[...ptrs.values()],d=Math.hypot(a.x-b.x,a.y-b.y);if(pd>0)tRad=clamp(tRad*pd/d,18,1100);pd=d}});
const up=e=>{ptrs.delete(e.pointerId);pd=0};dom.addEventListener('pointerup',up);dom.addEventListener('pointercancel',up);
dom.addEventListener('wheel',e=>{e.preventDefault();idle=0;tRad=clamp(tRad*(1+e.deltaY*.0012),18,1100)},{passive:false});
addEventListener('resize',()=>{R.setSize(innerWidth,innerHeight);cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix()});
// ---------- loop ----------
let t=0,last=performance.now();const v3=new T.Vector3();
function frame(now){requestAnimationFrame(frame);const dt=Math.min(.05,(now-last)/1000);last=now;t+=dt;idle+=dt;
 sunMat.uniforms.t.value=t;sun.rotation.y+=dt*.02;rays.material.rotation+=dt*.03;
 for(const b of sys){b.M+=b.n*dt;const E=kepler(b.M,b.o.e);b.pivot.position.set(b.o.a*(Math.cos(E)-b.o.e),0,b.b*Math.sin(E));b.mesh.rotation.y+=b.spin*dt;if(b.cloud)b.cloud.rotation.y+=dt*.12;
  for(const m of b.moons){m.mp.rotation.y+=m.s*dt*m.dir*.9;m.mm.rotation.y+=dt*.3}}
 belt.rotation.y+=dt*.012;kuiper.rotation.y+=dt*.002;
 // comet
 {const c=comet;c.M+=c.n*dt*(1+2.2/(1+Math.pow(Math.hypot(c.pv.position.x,c.pv.position.z)/40,2)));const E=kepler(c.M,c.o.e);c.pv.position.set(c.o.a*(Math.cos(E)-c.o.e),0,c.b*Math.sin(E));c.pv.getWorldPosition(v3);
  const dist=v3.length(),len=clamp(220/Math.max(dist,12),.2,3.2),dx=v3.x/dist,dy=v3.y/dist,dz=v3.z/dist;
  for(let i=0;i<c.N;i++){const k=i/c.N,s=k*k*26*len,j=(Math.random()-.5)*k*3.2;c.pos[i*3]=v3.x+dx*s+j;c.pos[i*3+1]=v3.y+dy*s+j*.6;c.pos[i*3+2]=v3.z+dz*s+j;const f=(1-k)*(1-k)*Math.min(1,len);c.col[i*3]=.55*f;c.col[i*3+1]=.8*f;c.col[i*3+2]=f}
  c.tail.geometry.attributes.position.needsUpdate=true;c.tail.geometry.attributes.color.needsUpdate=true}
 // camera
 if(idle>3)tAz+=dt*.035;az+=(tAz-az)*Math.min(1,dt*7);pol+=(tPol-pol)*Math.min(1,dt*7);rad+=(tRad-rad)*Math.min(1,dt*6);
 cam.position.set(rad*Math.sin(pol)*Math.sin(az),rad*Math.cos(pol),rad*Math.sin(pol)*Math.cos(az));cam.lookAt(0,0,0);
 R.render(scene,cam)}
requestAnimationFrame(frame);
setTimeout(()=>document.getElementById('ld').classList.add('h'),400);
})();
</script></body></html>
"""

components.html(SOLAR_HTML, height=900, scrolling=False)
