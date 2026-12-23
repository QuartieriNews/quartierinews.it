/* Roma in 3D: edifici veri (Geoportale di Roma Capitale), luce dell'ora vera.
   Unità: km da piazza Venezia (x est, y nord, z quota). Nessuna libreria, solo earcut per i tetti. */
function Roma(cv, base) {
const gl = cv.getContext('webgl2', {alpha: true, antialias: true, premultipliedAlpha: true, powerPreference: 'high-performance'});
if (!gl) return null;
const OX = -24, OY = -28, S = 56, NT = 28, TL = 2;
const PI = Math.PI, clamp = (v, a, b) => v < a ? a : v > b ? b : v, mix = (a, b, t) => a + (b - a) * t;
const smooth = t => t * t * (3 - 2 * t), ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;

/* ---------- shader ---------- */
const TESTA = `#version 300 es
precision highp float; precision highp int; precision highp sampler2DShadow;
uniform mat4 uVP; uniform vec4 uC; uniform vec4 uG; uniform sampler2D uDem, uTl;
const vec2 O=vec2(${OX}.,${OY}.); const float S=${S}.;
float ter(vec2 p){return texture(uDem,(p-O)/S).r*.001*uG.x;}
vec4 pro(vec3 w){vec2 d=w.xy-uC.xy; if(uG.w<.5) w.z-=dot(d,d)*uC.z; return uVP*vec4(w,1.);}
float gr(vec2 c){float t=uG.y-length(c)*.075-fract(sin(dot(c,vec2(12.98,78.23)))*4375.5)*.35; return clamp(1.-exp(-3.2*max(t,0.))*cos(4.2*max(t,0.)),0.,1.3);}
`;
const LUCE = `#version 300 es
precision highp float; precision highp int; precision highp sampler2DShadow;
uniform vec3 uEye,uSun,uSunC,uAmb,uFog; uniform float uExp; uniform vec4 uF; uniform vec4 uC; uniform sampler2DShadow uSh; uniform mat4 uSM; uniform vec4 uS2;
out vec4 o;
float h2(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
vec3 L(vec3 c){return c*c*(c*.3+.7);}
float ombra(vec3 w){vec3 q=(uSM*vec4(w,1.)).xyz*.5+.5; vec2 e=abs(q.xy-.5)*2.; float f=smoothstep(1.,.86,max(e.x,e.y)); if(f<=0.||q.z>1.) return 1.;
 float t=uS2.x,z=q.z-uS2.y,s=0.; s+=texture(uSh,vec3(q.xy+vec2(-.7,-.3)*t,z)); s+=texture(uSh,vec3(q.xy+vec2(.7,.3)*t,z)); s+=texture(uSh,vec3(q.xy+vec2(-.3,.7)*t,z)); s+=texture(uSh,vec3(q.xy+vec2(.3,-.7)*t,z));
 return mix(1.,s*.25,f);}
float nube(vec2 p){return 1.-.42*uF.w*smoothstep(.52,.78,vn(p*.16+vec2(uF.z*.012,uF.z*.004))*.65+vn(p*.41-vec2(uF.z*.01,0.))*.35);}
vec3 fine(vec3 c,vec3 w){float d=length(w-uEye); float f=1.-exp(-pow(d/uF.x,2.2)); f=max(f,smoothstep(.62,1.,length(w.xy-uC.xy)/uF.y)); c*=uExp; c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.); c=pow(c,vec3(.4545)); float g=dot(c,vec3(.3,.59,.11)); c=mix(vec3(g),c,1.10); return mix(c,uFog,f);}
`;
const VS_TERRA = TESTA + `layout(location=0) in vec2 aP; uniform float uR; out vec3 vW;
void main(){float l=length(aP); vec2 p=uC.xy+aP*(l*l*.93+.07)*uR; vW=vec3(p,ter(p)); gl_Position=pro(vW);}`;
const FS_TERRA = LUCE + `in vec3 vW; uniform sampler2D uAcq,uVer,uDen; uniform vec4 uN;
void main(){vec2 uv=(vW.xy-vec2(${OX}.,${OY}.))/${S}.; uv.y=1.-uv.y; float wa=texture(uAcq,uv).r,pk=texture(uVer,uv).r,de=texture(uDen,uv).r;
 float dist=length(vW-uEye);
 float e=max(fwidth(wa),.012); float W=smoothstep(.5-e,.5+e,wa); float e2=max(fwidth(pk),.02); float K=smoothstep(.5-e2,.5+e2,pk);
 float n=vn(vW.xy*1.7),m=vn(vW.xy*6.1+n*2.),g=vn(vW.xy*90.); vec2 cq=vW.xy*mat2(.82,.57,-.57,.82)*vec2(1.5,2.3)+vec2(n*.35,m*.12); vec2 cel=floor(cq); float cf=smoothstep(1.1,.25,max(fwidth(vW.x),fwidth(vW.y))*2.3); float hc=mix(.45,h2(cel),cf);
 vec3 campi=mix(mix(L(vec3(.74,.74,.54)),L(vec3(.64,.69,.47)),hc),L(vec3(.80,.76,.60)),step(.74,h2(cel+7.))*cf); campi*=1.+(.30*m-.15)*cf;
 vec3 verde=mix(L(vec3(.33,.46,.29)),L(vec3(.47,.57,.35)),m)*(.8+.35*vn(vW.xy*17.)*mix(1.,g+.5,smoothstep(6.,.5,dist)));
 vec3 strada=mix(L(vec3(.80,.76,.70)),L(vec3(.70,.67,.64)),m)*(.94+.1*g);
 vec3 c=mix(campi*(1.-.55*uN.x),verde*(1.-.3*uN.x),K*.92); c=mix(c,strada,smoothstep(.10,.42,de)*(1.-K*.75));
 vec3 N=normalize(cross(dFdx(vW),dFdy(vW))); if(N.z<0.)N=-N; N=normalize(mix(vec3(0,0,1),N,.75));
 float sh=ombra(vW)*nube(vW.xy); float nl=max(dot(N,uSun),0.);
 vec3 col=c*(uAmb*(1.-.25*smoothstep(.2,.8,de))+uSunC*nl*sh);
 float dn=smoothstep(.08,.75,de); float grana=mix(1.,.25+1.6*pow(vn(vW.xy*31.),2.),.85);
 col+=uN.x*vec3(1.,.56,.22)*dn*mix(.8,grana,uN.w)*uN.y; 
 if(W>.001){vec3 V=normalize(uEye-vW); float fr=clamp(1./max(uF.y*.12,.02),.3,60.); vec2 q=vW.xy*fr*9.; float t=uF.z; float a=vn(q+t*.55)-vn(q*1.31-t*.45+9.),b=vn(q*1.17-t*.5+4.)-vn(q*.93+t*.6+2.);
  vec3 Nw=normalize(vec3(a*.16,b*.16,1.)); float F=.03+.97*pow(1.-max(dot(Nw,V),0.),4.); vec3 R=reflect(-V,Nw);
  vec3 prof=mix(L(vec3(.20,.42,.44)),L(vec3(.07,.33,.46)),smoothstep(.6,.95,wa)); vec3 aq=prof*(uAmb*1.1+uSunC*.42*sh)*.9; aq=mix(aq,uFog*uFog*1.05,F*.72);
  aq+=uSunC*(pow(max(dot(R,uSun),0.),240.)*7.+pow(max(dot(R,uSun),0.),26.)*.28)*sh; aq+=uN.x*vec3(1.,.6,.28)*smoothstep(.45,.62,wa)*(1.-smoothstep(.62,.8,wa))*.07*dn;
  col=mix(col,aq,W);}
 o=vec4(fine(col,vW),1.);}`;
/* edifici: scatole lontane, muri e tetti veri vicino */
const VS_SCAT = TESTA + `layout(location=0) in vec3 aV; layout(location=1) in vec3 aN; layout(location=2) in vec2 iP; layout(location=3) in vec4 iD;
uniform float uLar; out vec3 vW,vN; out vec4 vI;
void main(){vec2 c=O+iP*S; float h=iD.w*.1275; float st=texelFetch(uTl,ivec2((c-O)/${TL}.),0).r; float g=gr(c)*(1.-st);
 if(g<.012){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec2 z=iD.xy*iD.xy*.4*uLar; float a=iD.z*1.5708,s=sin(a),k=cos(a); mat2 R=mat2(k,s,-s,k); float H=fract(sin(dot(iP,vec2(7919.1,104729.7)))*437.585);
 vec2 p=c+R*(aV.xy*z); float b=ter(c); vW=vec3(p,mix(b-.006*uG.x,b+h*uC.w*g,aV.z)); vN=vec3(R*aN.xy,aN.z);
 float al=(aN.x!=0.?aV.y*z.y:aV.x*z.x)*1000.; vI=vec4(H,mix(-6.,h*1000.,aV.z),al,length(c)); gl_Position=pro(vW);}`;
const VS_MURO = TESTA + `layout(location=0) in vec2 aV; layout(location=1) in vec2 iA; layout(location=2) in vec2 iB; layout(location=3) in vec2 iM; layout(location=4) in vec4 iD;
uniform vec3 uT; out vec3 vW,vN; out vec4 vI;
vec2 pt(vec2 q){return uT.xy+(q*2.-.5)*${TL}.;}
void main(){vec2 A=pt(iA),B=pt(iB),M=pt(iM); float h=iD.x*.1275; float b=ter(M); vec2 p=mix(A,B,aV.x),d=B-A; vW=vec3(p,mix(b-.01*uG.x,b+h*uC.w*uT.z,aV.y)); vN=vec3(normalize(vec2(d.y,-d.x)+1e-9),0.);
 vI=vec4(iD.y,mix(-6.,h*1000.,aV.y),aV.x*length(d)*1000.+iD.y*40.,length(M)); gl_Position=pro(vW);}`;
const VS_TETTO = TESTA + `layout(location=0) in vec2 iA; layout(location=2) in vec2 iM; layout(location=3) in vec4 iD; uniform vec3 uT; out vec3 vW,vN; out vec4 vI;
vec2 pt(vec2 q){return uT.xy+(q*2.-.5)*${TL}.;}
void main(){vec2 A=pt(iA),M=pt(iM); float h=iD.x*.1275; vW=vec3(A,ter(M)+h*uC.w*uT.z); vN=vec3(0,0,1); vI=vec4(iD.y,h*1000.,0.,length(M)); gl_Position=pro(vW);}`;
const FS_CASE = LUCE + `in vec3 vW,vN; in vec4 vI; uniform vec4 uN;
vec3 muro(float h){h*=7.; return h<1.?L(vec3(.91,.74,.50)):h<2.?L(vec3(.90,.70,.58)):h<3.?L(vec3(.95,.89,.78)):h<4.?L(vec3(.93,.82,.60)):h<5.?L(vec3(.83,.56,.42)):h<6.?L(vec3(.87,.83,.76)):L(vec3(.96,.93,.88));}
vec3 tetto(float h,float r){float c=mix(.62,.30,smoothstep(1.5,5.,r)); return h<c?mix(L(vec3(.80,.49,.35)),L(vec3(.86,.60,.44)),fract(h*37.)):mix(L(vec3(.86,.81,.73)),L(vec3(.76,.73,.69)),fract(h*53.));}
void main(){float H=vI.x; bool su=vN.z>.5; vec3 N=normalize(vN); float dist=length(vW-uEye); vec3 c=su?tetto(H,vI.w):muro(fract(H*13.7));
 vec3 em=vec3(0); float lum=0.;
 if(!su){vec2 g=vec2(vI.z/3.1,vI.y/3.25); vec2 f=fract(g),i=floor(g); vec2 fw=fwidth(g); float lod=1.-smoothstep(.22,.75,max(fw.x,fw.y)); vec2 aa=fw*.8+.01;
  float fin=smoothstep(.27-aa.x,.27+aa.x,f.x)*smoothstep(.73+aa.x,.73-aa.x,f.x)*smoothstep(.26-aa.y,.26+aa.y,f.y)*smoothstep(.80+aa.y,.80-aa.y,f.y)*step(0.,vI.y);
  float r=h2(i+floor(H*997.)); float acc=step(r,uN.z); float cal=fract(r*71.); vec3 lc=cal<.62?vec3(1.,.66,.30):cal<.9?vec3(1.,.82,.55):vec3(.62,.80,1.);
  c=mix(c,c*vec3(.36,.40,.47),fin*lod*.72); em=lc*mix(uN.z*mix(.20,.10,uN.w),fin*acc,lod)*(.55+.9*fract(r*17.)); c*=mix(.70,1.,smoothstep(-1.,13.,vI.y)); lum=exp(-max(vI.y,0.)*.16);}
 float sh=ombra(vW+N*uS2.z)*nube(vW.xy); float nl=max(dot(N,uSun),0.);
 vec3 col=c*(uAmb*(.62+.38*N.z)+uSunC*nl*sh); col+=uSunC*c*.10*max(dot(N.xy,-uSun.xy),0.)*(1.-N.z);
 col+=uN.x*(em*1.25+c*vec3(1.,.58,.26)*(su?.012:lum*.34)+uN.w*vec3(1.,.47,.13)*(su?.10:.62)*(.12+3.2*pow(fract(H*71.3),7.)));
 o=vec4(fine(col,vW),1.);}`;
/* Raccordo, auto, pini, storni */
const VS_GRA = TESTA + `layout(location=0) in vec2 aP; layout(location=1) in vec3 aQ; uniform float uLz; out vec3 vW; out float vS;
void main(){vec2 p=aP+aQ.xy*aQ.z*uLz; vW=vec3(p,ter(p)+uLz*.12); vS=aQ.z; gl_Position=pro(vW);}`;
const FS_GRA = LUCE + `in vec3 vW; in float vS; uniform vec4 uN; void main(){vec3 c=L(vec3(.93,.90,.84)); vec3 col=c*(uAmb+uSunC*max(uSun.z,0.)*ombra(vW))+uN.x*vec3(1.,.55,.2)*.55*(1.-.5*abs(vS)); o=vec4(fine(col,vW),1.);}`;
const VS_AUTO = TESTA + `layout(location=0) in float aI; uniform sampler2D uVia; uniform vec3 uA; out vec3 vW; out float vD;
void main(){float d=aI-2.*floor(aI/2.)<.5?1.:-1.; float r=fract(sin(aI*91.7)*4753.3); float t=fract(fract(aI*.61803)+d*(uG.z*(.00042+.0002*r))); float x=t*720.; int i=int(x); vec2 a=texelFetch(uVia,ivec2(i%720,0),0).rg,b=texelFetch(uVia,ivec2((i+1)%720,0),0).rg; vec2 u=normalize(b-a); vec2 p=mix(a,b,fract(x))+vec2(u.y,-u.x)*d*uA.x*(.45+.4*r);
 vW=vec3(p,ter(p)+uA.x*.2); vD=d; gl_Position=pro(vW); gl_PointSize=clamp(uA.y*uA.z/gl_Position.w,1.4*uA.z,7.*uA.z);}`;
const FS_AUTO = LUCE + `in vec3 vW; in float vD; uniform vec4 uN; void main(){vec2 q=gl_PointCoord-.5; float a=smoothstep(.5,.2,length(q)); vec3 c=mix(vec3(.95),vD>0.?vec3(1.,.93,.75)*2.2:vec3(1.,.12,.06)*1.7,uN.x); o=vec4(fine(c,vW)*a,a);}`;
const VS_PINO = TESTA + `layout(location=0) in vec3 aV; layout(location=1) in vec4 aN; layout(location=2) in vec4 iP; uniform float uK; out vec3 vW,vN; out vec4 vI;
void main(){float h=iP.z*uK; float b=ter(iP.xy); vec3 q=aV*vec3(h*.52,h*.52,h); float a=iP.w*40.; mat2 R=mat2(cos(a),sin(a),-sin(a),cos(a)); q.xy=R*q.xy; vW=vec3(iP.xy+q.xy,b+q.z); vN=vec3(R*aN.xy,aN.z); vI=vec4(iP.w,aN.w,aV.z,0.); gl_Position=pro(vW);}`;
const FS_PINO = LUCE + `in vec3 vW,vN; in vec4 vI; uniform vec4 uN; void main(){vec3 c=vI.y<.5?L(vec3(.52,.40,.32)):mix(L(vec3(.24,.40,.22)),L(vec3(.38,.52,.26)),fract(vI.x*9.))*(.62+.5*smoothstep(.68,1.,vI.z)); vec3 N=normalize(vN); vec3 col=c*(uAmb*(.6+.4*N.z)+uSunC*max(dot(N,uSun)*.85+.15,0.)*ombra(vW+N*uS2.z)); col+=uN.x*c*vec3(1.,.6,.3)*.05; o=vec4(fine(col,vW),1.);}`;
const VS_STOR = TESTA + `layout(location=0) in float aI; uniform vec4 uV; out float vA;
vec3 fl(float t){return vec3(sin(t*.31)*1.1+sin(t*.17+1.3)*.8,cos(t*.23)*.9+sin(t*.41)*.4,sin(t*.37)*.22);}
void main(){float r=fract(sin(aI*12.9898)*43758.5),s=fract(sin(aI*78.233)*24634.6),q=fract(sin(aI*37.719)*9634.3); float t=uG.z*.9-pow(r,1.6)*2.1; vec3 c=fl(t); float al=q*6.283+t*1.3,be=(s-.5)*3.1; float R=(.10+.20*sqrt(fract(q*7.3)))*(1.+.8*sin(t*1.1+be))*(1.1-.55*r); vec3 k=vec3(cos(al)*cos(be)*(1.2+.5*sin(t*.7)),sin(al)*cos(be),sin(be)*.62)*R;
 k+=.028*vec3(sin(t*5.+aI),cos(t*4.3+aI*1.7),sin(t*4.7+aI*.7)); vec3 w=vec3(uV.xy+(c.xy+k.xy)*uV.z,uV.w+(c.z+k.z)*uV.z*.9); vA=1.; gl_Position=pro(w); gl_PointSize=max(1.5,uV.z*5.5/gl_Position.w);}`;
const FS_STOR = `#version 300 es
precision highp float; uniform float uOp; out vec4 o; void main(){float a=smoothstep(.5,.25,length(gl_PointCoord-.5))*uOp; o=vec4(vec3(.06,.06,.09)*a,a);}`;
const FS_NULLA = `#version 300 es
precision highp float; void main(){}`;

function prog(v, f) {
  const p = gl.createProgram();
  for (const [t, s] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) { const x = gl.createShader(t); gl.shaderSource(x, s); gl.compileShader(x); if (!gl.getShaderParameter(x, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(x) + '\n' + s.slice(0, 200)); gl.attachShader(p, x); }
  gl.linkProgram(p); if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  const u = {}; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS); for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
  return {p, u};
}
const P = {terra: prog(VS_TERRA, FS_TERRA), scat: prog(VS_SCAT, FS_CASE), muro: prog(VS_MURO, FS_CASE), tetto: prog(VS_TETTO, FS_CASE), gra: prog(VS_GRA, FS_GRA), auto: prog(VS_AUTO, FS_AUTO), pino: prog(VS_PINO, FS_PINO), stor: prog(VS_STOR, FS_STOR),
  oScat: prog(VS_SCAT, FS_NULLA), oMuro: prog(VS_MURO, FS_NULLA), oTetto: prog(VS_TETTO, FS_NULLA), oPino: prog(VS_PINO, FS_NULLA)};

/* ---------- geometrie fisse ---------- */
const buf = (d, t = gl.ARRAY_BUFFER, u = gl.STATIC_DRAW) => { const b = gl.createBuffer(); gl.bindBuffer(t, b); gl.bufferData(t, d, u); return b; };
const att = (i, n, t, norm, st, off, div) => { gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i, n, t, norm, st, off); if (div) gl.vertexAttribDivisor(i, div); };
/* terreno: anelli radiali attorno alla vista */
const TER = (() => { const A = 144, B = 96, v = [], ix = []; for (let j = 0; j <= B; j++) for (let i = 0; i < A; i++) { const r = j / B, a = i / A * 2 * PI; v.push(Math.cos(a) * r, Math.sin(a) * r); }
  for (let j = 0; j < B; j++) for (let i = 0; i < A; i++) { const a = j * A + i, b = j * A + (i + 1) % A, c = a + A, d = b + A; ix.push(a, c, b, b, c, d); }
  const vao = gl.createVertexArray(); gl.bindVertexArray(vao); buf(new Float32Array(v)); att(0, 2, gl.FLOAT, false, 0, 0); buf(new Uint16Array(ix), gl.ELEMENT_ARRAY_BUFFER); gl.bindVertexArray(null); return {vao, n: ix.length}; })();
const CUBO = (() => { const v = [], q = (a, n) => { for (const i of [0, 1, 2, 0, 2, 3]) v.push(...a[i], ...n); };
  q([[-.5, -.5, 1], [.5, -.5, 1], [.5, .5, 1], [-.5, .5, 1]], [0, 0, 1]); q([[-.5, -.5, 0], [.5, -.5, 0], [.5, -.5, 1], [-.5, -.5, 1]], [0, -1, 0]); q([[.5, .5, 0], [-.5, .5, 0], [-.5, .5, 1], [.5, .5, 1]], [0, 1, 0]); q([[.5, -.5, 0], [.5, .5, 0], [.5, .5, 1], [.5, -.5, 1]], [1, 0, 0]); q([[-.5, .5, 0], [-.5, -.5, 0], [-.5, -.5, 1], [-.5, .5, 1]], [-1, 0, 0]);
  return {b: buf(new Float32Array(v)), n: v.length / 6}; })();
const QUAD = buf(new Float32Array([0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1]));
const PINO = (() => { const v = [], M = 7, t = (a, b, c, n) => { for (const p of [a, b, c]) v.push(...p, ...(n || [p[0] * 1.2, p[1] * 1.2, (p[2] - .74) * 4]), n ? 0 : 1); };
  for (let i = 0; i < 4; i++) { const a = i * PI / 2, b = a + PI / 2, r = .05, A = [Math.cos(a) * r, Math.sin(a) * r], B = [Math.cos(b) * r, Math.sin(b) * r], n = [Math.cos(a + PI / 4), Math.sin(a + PI / 4), 0]; t([...A, 0], [...B, 0], [...B, .78], n); t([...A, 0], [...B, .78], [...A, .78], n); }
  const an = [[.5, .70], [.98, .78], [.72, .93], [0, 1]]; for (let i = 0; i < M; i++) { const a = i / M * 2 * PI, b = (i + 1) / M * 2 * PI, c = (r, z, x) => [Math.cos(x) * r, Math.sin(x) * r, z]; t([0, 0, .72], c(...an[0], b), c(...an[0], a)); for (let k = 0; k < 3; k++) { t(c(...an[k], a), c(...an[k], b), c(...an[k + 1], b)); if (k < 2) t(c(...an[k], a), c(...an[k + 1], b), c(...an[k + 1], a)); } }
  return {b: buf(new Float32Array(v)), n: v.length / 7}; })();
const NAUTO = 760, NSTOR = 2600; const seq = buf(Float32Array.from({length: NSTOR}, (_, i) => i));
const VSEQ = gl.createVertexArray(); gl.bindVertexArray(VSEQ); gl.bindBuffer(gl.ARRAY_BUFFER, seq); att(0, 1, gl.FLOAT, false, 0, 0); gl.bindVertexArray(null);

/* ---------- texture ---------- */
const tex = (unit, w, h, inf, fmt, type, data, filt, wrap) => { const t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(gl.TEXTURE_2D, t); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.texImage2D(gl.TEXTURE_2D, 0, inf, w, h, 0, fmt, type, data); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, filt); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, filt); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, wrap || gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, wrap || gl.CLAMP_TO_EDGE); return t; };
const UNI = {uDem: 0, uAcq: 1, uVer: 2, uDen: 3, uTl: 4, uSh: 5, uVia: 6};
const stato = new Uint8Array(NT * NT); let tTl, SHN = 2048, fbo, tVia, dem = null, verde = null, dens = null, graVao, graN;
tex(4, NT, NT, gl.R8, gl.RED, gl.UNSIGNED_BYTE, stato, gl.NEAREST);
const tSh = tex(5, SHN, SHN, gl.DEPTH_COMPONENT24, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.COMPARE_REF_TO_TEXTURE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_FUNC, gl.LEQUAL);
fbo = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, tSh, 0); gl.drawBuffers([gl.NONE]); gl.readBuffer(gl.NONE); gl.bindFramebuffer(gl.FRAMEBUFFER, null);

const bin = async (n, prog) => { const r = await fetch(base + n); if (!r.ok) throw new Error(n + ' ' + r.status); return await r.arrayBuffer(); };
const img = n => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => no(new Error(n)); i.src = base + n; });
const grigi = i => { const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const x = c.getContext('2d', {willReadFrequently: true}); x.drawImage(i, 0, 0); const d = x.getImageData(0, 0, i.width, i.height).data, o = new Uint8Array(i.width * i.height); for (let k = 0; k < o.length; k++) o[k] = d[k * 4]; return {w: i.width, h: i.height, d: o}; };
const campione = (m, x, y) => m ? m.d[clamp(Math.floor((1 - (y - OY) / S) * m.h), 0, m.h - 1) * m.w + clamp(Math.floor((x - OX) / S * m.w), 0, m.w - 1)] : 0;
const quota = (x, y) => { if (!dem) return 0; const u = clamp((x - OX) / S * 512 - .5, 0, 510.99), v = clamp((y - OY) / S * 512 - .5, 0, 510.99), i = u | 0, j = v | 0, f = u - i, g = v - j, k = j * 512 + i; return (mix(mix(dem[k], dem[k + 1], f), mix(dem[k + 512], dem[k + 513], f), g)) / 1000; };

/* ---------- città ---------- */
const pezzi = [];
const CL = 14, CK = S / CL;
function aggiungi(ab0) { const u = new Uint16Array(ab0), N = ab0.byteLength / 8, conta = new Uint32Array(CL * CL + 1), ce = new Uint8Array(N); for (let i = 0; i < N; i++) { const c = (u[i * 4 + 1] * CL >> 16) * CL + (u[i * 4] * CL >> 16); ce[i] = c; conta[c + 1]++; } for (let c = 0; c < CL * CL; c++) conta[c + 1] += conta[c]; const w = conta.slice(), ab = new ArrayBuffer(ab0.byteLength); { const ia = new Uint32Array(ab0), ib = new Uint32Array(ab); for (let i = 0; i < N; i++) { const k = w[ce[i]]++; ib[k * 2] = ia[i * 2]; ib[k * 2 + 1] = ia[i * 2 + 1]; } }
  const vao = gl.createVertexArray(); gl.bindVertexArray(vao); gl.bindBuffer(gl.ARRAY_BUFFER, CUBO.b); att(0, 3, gl.FLOAT, false, 24, 0); att(1, 3, gl.FLOAT, false, 24, 12); const bi = buf(ab); att(2, 2, gl.UNSIGNED_SHORT, true, 8, 0, 1); att(3, 4, gl.UNSIGNED_BYTE, true, 8, 4, 1); gl.bindVertexArray(null); pezzi.push({vao, bi, conta, n: N, t0: orologio}); ombreVecchie = true; }
const tess = new Map(); let ordine = 0;
function costruisci(tx, ty, ab) {
  const [nE, nH, nV] = new Uint32Array(ab, 0, 3), H = new Uint8Array(ab, 12, nH), V = new Uint16Array(ab, 12 + nH, nV * 2);
  const mu = new ArrayBuffer(nV * 16), M16 = new Uint16Array(mu), M8 = new Uint8Array(mu), tv = new ArrayBuffer(nV * 12), T16 = new Uint16Array(tv), T8 = new Uint8Array(tv), ix = []; let h = 0, v = 0;
  for (let e = 0; e < nE; e++) { const nr = H[h++], al = H[h++], v0 = v; let tot = 0; const rn = []; for (let r = 0; r < nr; r++) { rn.push(H[h]); tot += H[h++]; }
    let cx = 0, cy = 0; for (let k = 0; k < rn[0]; k++) { cx += V[(v0 + k) * 2]; cy += V[(v0 + k) * 2 + 1]; } cx = cx / rn[0] | 0; cy = cy / rn[0] | 0; const hs = (cx * 31 + cy * 17 + e * 7) & 255;
    const co = new Array(tot * 2), bu = []; let q = 0;
    rn.forEach((n, r) => { if (r) bu.push(q); for (let k = 0; k < n; k++) { const a = v + k, b = v + (k + 1) % n, o = (v + k) * 8, x = V[a * 2], y = V[a * 2 + 1]; co[(q + k) * 2] = x; co[(q + k) * 2 + 1] = y; M16[o] = x; M16[o + 1] = y; M16[o + 2] = V[b * 2]; M16[o + 3] = V[b * 2 + 1]; M16[o + 4] = cx; M16[o + 5] = cy; M8[o * 2 + 12] = al; M8[o * 2 + 13] = hs; const t = a * 6; T16[t] = x; T16[t + 1] = y; T16[t + 2] = cx; T16[t + 3] = cy; T8[t * 2 + 8] = al; T8[t * 2 + 9] = hs; } v += n; q += n; });
    if (tot === 4 && nr === 1) ix.push(v0, v0 + 1, v0 + 2, v0, v0 + 2, v0 + 3); else for (const i of earcut(co, bu.length ? bu : null, 2)) ix.push(v0 + i);
  }
  const t = {tx, ty, x: OX + tx * TL, y: OY + ty * TL, st: 0, nM: nV, nT: ix.length, edifici: nE, uso: ++ordine};
  t.vM = gl.createVertexArray(); gl.bindVertexArray(t.vM); gl.bindBuffer(gl.ARRAY_BUFFER, QUAD); att(0, 2, gl.FLOAT, false, 0, 0); t.b = [buf(mu)]; att(1, 2, gl.UNSIGNED_SHORT, true, 16, 0, 1); att(2, 2, gl.UNSIGNED_SHORT, true, 16, 4, 1); att(3, 2, gl.UNSIGNED_SHORT, true, 16, 8, 1); att(4, 4, gl.UNSIGNED_BYTE, true, 16, 12, 1);
  t.vT = gl.createVertexArray(); gl.bindVertexArray(t.vT); t.b.push(buf(tv)); att(0, 2, gl.UNSIGNED_SHORT, true, 12, 0); att(2, 2, gl.UNSIGNED_SHORT, true, 12, 4); att(3, 4, gl.UNSIGNED_BYTE, true, 12, 8); t.b.push(buf(new Uint32Array(ix), gl.ELEMENT_ARRAY_BUFFER));
  /* pini dove c'è verde e non ci sono case */
  const p = []; let s = tx * 977 + ty * 131 + 7; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < 5200 && p.length < 4 * 900; i++) { const x = t.x + rnd() * TL, y = t.y + rnd() * TL, g = campione(verde, x, y), d = campione(dens, x, y), c = rnd(); if (campione(acqua, x, y) > 118) continue; if (g > 132 ? d < 60 && c < .55 : d > 25 && d < 95 && c < .06) p.push(x, y, .009 + rnd() * .009, rnd()); }
  t.nP = p.length / 4; t.vP = gl.createVertexArray(); gl.bindVertexArray(t.vP); gl.bindBuffer(gl.ARRAY_BUFFER, PINO.b); att(0, 3, gl.FLOAT, false, 28, 0); att(1, 4, gl.FLOAT, false, 28, 12); t.b.push(buf(new Float32Array(p))); att(2, 4, gl.FLOAT, false, 16, 0, 1); gl.bindVertexArray(null);
  return t;
}
let acqua = null, perse = 0;
function vicine(x, y, n = 4) { const l = []; const cx = Math.floor((x - OX) / TL), cy = Math.floor((y - OY) / TL); for (let j = cy - 1; j <= cy + 1; j++) for (let i = cx - 1; i <= cx + 1; i++) if (i >= 0 && j >= 0 && i < NT && j < NT) { const dx = Math.max(Math.abs(x - (OX + i * TL + 1)) - 1, 0), dy = Math.max(Math.abs(y - (OY + j * TL + 1)) - 1, 0); const d = Math.hypot(dx, dy); if (d < .95) l.push([d, i, j]); } return l.sort((a, b) => a[0] - b[0]).slice(0, n); }
function prepara(x, y) { return Promise.all(vicine(x, y).map(([, i, j]) => { const k = i + '_' + j; if (tess.has(k)) { const t = tess.get(k); if (t.uso) t.uso = ++ordine; return t.p; } if (indice && !indice.has(k)) return; const r = {}; tess.set(k, r); return r.p = tessera(i, j).then(ab => { const t = costruisci(i, j, ab); t.p = r.p; tess.set(k, t); }).catch(() => { tess.delete(k); perse++; }); })); }
let indice = null; const righe = {};
/* sul sito ogni tessera è un file; nell'anteprima stanno raccolte per riga */
function tessera(i, j) { if (!window.QN_RIGHE) return bin('t/' + i + '_' + j + '.bin'); return (righe[j] = righe[j] || bin('r' + j + '.bin')).then(ab => { const h = new Uint32Array(ab, 0, 1)[0], t = new Uint32Array(ab, 4, h * 3); for (let k = 0; k < h; k++) if (t[k * 3] === i) return ab.slice(t[k * 3 + 1], t[k * 3 + 1] + t[k * 3 + 2]); throw new Error('manca'); }); }

/* ---------- vista, sole, colori ---------- */
const cam = {x: 0, y: 0, d: 46, p: 27, yaw: .74}, giro = {yaw: 0, p: 0}; let W = 1, Hh = 1, dpr = 1, orologio = 0, ombreVecchie = true, ultimaOmbra = {}, minuti = null, orizz = .4, fotog = 0, quanti = 1, pronta = false, volo = null, viva = true;
const fov = () => W < Hh ? 54 : 44, PP = () => W < Hh ? .62 : .64;
const mul = (a, b) => { const o = new Float32Array(16); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { let s = 0; for (let k = 0; k < 4; k++) s += a[k * 4 + j] * b[i * 4 + k]; o[i * 4 + j] = s; } return o; };
const guarda = (e, f, u) => { let z = [e[0] - f[0], e[1] - f[1], e[2] - f[2]], l = Math.hypot(...z); z = z.map(v => v / l); let x = [u[1] * z[2] - u[2] * z[1], u[2] * z[0] - u[0] * z[2], u[0] * z[1] - u[1] * z[0]]; l = Math.hypot(...x); x = x.map(v => v / l); const y = [z[1] * x[2] - z[2] * x[1], z[2] * x[0] - z[0] * x[2], z[0] * x[1] - z[1] * x[0]]; const d = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -d(x, e), -d(y, e), -d(z, e), 1]); };
function sole(min) { /* posizione del sole a Roma all'ora indicata (minuti dalla mezzanotte locale) */
  const a = new Date(), f = new Intl.DateTimeFormat('en-GB', {timeZone: 'Europe/Rome', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'}).format(a).split(':'), ora = +f[0] * 60 + +f[1]; const t = a.getTime() + ((min == null ? ora : min) - ora) * 6e4;
  const n = t / 864e5 + 2440587.5 - 2451545, r = PI / 180, g = (357.529 + .98560028 * n) * r, q = 280.459 + .98564736 * n, l = (q + 1.915 * Math.sin(g) + .02 * Math.sin(2 * g)) * r, e = 23.439 * r, ra = Math.atan2(Math.cos(e) * Math.sin(l), Math.cos(l)), de = Math.asin(Math.sin(e) * Math.sin(l)), st = ((18.697374558 + 24.06570982441908 * n) * 15 + 12.4823) * r, ha = st - ra, la = 41.8958 * r;
  const al = Math.asin(Math.sin(la) * Math.sin(de) + Math.cos(la) * Math.cos(de) * Math.cos(ha)), az = Math.atan2(-Math.sin(ha), Math.tan(de) * Math.cos(la) - Math.sin(la) * Math.cos(ha)); return {al: al / r, az, ora: min == null ? ora : min}; }
/* altezza del sole → cielo alto, orizzonte, luce, ambiente, notte */
const LC = [[-18, [5, 10, 30], [26, 40, 88], [.10, .13, .25], [.018, .027, .062], 1], [-9, [9, 22, 66], [66, 70, 138], [.09, .11, .22], [.040, .054, .118], 1], [-4, [22, 48, 118], [226, 122, 112], [.10, .08, .10], [.13, .14, .25], .85], [0, [44, 86, 160], [255, 158, 96], [1.05, .46, .20], [.22, .22, .34], .45], [5, [58, 122, 200], [255, 205, 148], [1.75, 1.08, .58], [.30, .32, .42], .06], [13, [40, 122, 212], [190, 219, 238], [2.05, 1.62, 1.12], [.34, .40, .52], 0], [30, [24, 110, 214], [164, 210, 242], [2.15, 1.92, 1.58], [.36, .44, .56], 0], [90, [18, 100, 208], [150, 204, 242], [2.2, 2.05, 1.8], [.38, .46, .58], 0]];
function luce(al) { let i = 0; while (i < LC.length - 2 && al > LC[i + 1][0]) i++; const a = LC[i], b = LC[i + 1], t = clamp((al - a[0]) / (b[0] - a[0]), 0, 1), m = k => a[k].map((v, j) => mix(v, b[k][j], t)); return {alto: m(1), oriz: m(2), sole: m(3), amb: m(4), notte: mix(a[5], b[5], t)}; }

let V = {};
function vista() {
  const p = clamp(cam.p + giro.p, 12, 62) * PI / 180, y = cam.yaw + giro.yaw, d = cam.d, lon = clamp(Math.log(d / .7) / Math.log(46 / .7), 0, 1);
  const zt = mix(1.15, 3.2, lon), zs = mix(1.12, 9.5, Math.pow(lon, 1.6)), R = d * mix(17, 8.5, lon), bend = 1 / (2 * R);
  const tz = quota(cam.x, cam.y) * zt, f = [Math.sin(y), Math.cos(y)], e = [cam.x - f[0] * Math.cos(p) * d, cam.y - f[1] * Math.cos(p) * d, tz + Math.sin(p) * d];
  /* mai sotto terra */ const dd = Math.pow(Math.cos(p) * d, 2) * bend, qe = quota(e[0], e[1]) * zt - dd + .02 * d; if (e[2] < qe) e[2] = qe;
  const vm = guarda(e, [cam.x, cam.y, tz], [0, 0, 1]), t = 1 / Math.tan(fov() * PI / 360), nr = d * .06, fr = d * 9 + 4, pr = new Float32Array([t * Hh / W, 0, 0, 0, 0, t, 0, 0, 0, 2 * PP() - 1, (fr + nr) / (nr - fr), -1, 0, 0, 2 * fr * nr / (nr - fr), 0]);
  V = {vp: mul(pr, vm), e, f, tz, zt, zs, bend, lon, d, R, p};
  let top = -9; for (let s = .5; s < 12; s *= 1.18) { const X = proietta(cam.x + f[0] * d * s, cam.y + f[1] * d * s, 0, true); if (X && X[1] > top) top = X[1]; } V.oriz = (1 - top) / 2;
}
function proietta(x, y, h, ndc) { const dx = x - cam.x, dy = y - cam.y, z = quota(x, y) * V.zt + h - (dx * dx + dy * dy) * V.bend, m = V.vp, w = m[3] * x + m[7] * y + m[11] * z + m[15]; if (w <= 0) return null; const a = (m[0] * x + m[4] * y + m[8] * z + m[12]) / w, b = (m[1] * x + m[5] * y + m[9] * z + m[13]) / w; return ndc ? [a, b] : [(a + 1) / 2 * W, (1 - b) / 2 * Hh, w]; }

function uni(p, ombra) { const u = p.u; gl.useProgram(p.p); for (const k in UNI) if (u[k]) gl.uniform1i(u[k], UNI[k]);
  if (u.uC) gl.uniform4f(u.uC, cam.x, cam.y, V.bend, V.zs); if (u.uVP) gl.uniformMatrix4fv(u.uVP, false, ombra || V.vp); if (u.uG) gl.uniform4f(u.uG, V.zt, 99, orologio, ombra ? 1 : 0);
  if (ombra) return p; const c = V.col; if (u.uEye) gl.uniform3fv(u.uEye, V.ep); if (u.uSun) gl.uniform3fv(u.uSun, V.sun); if (u.uSunC) gl.uniform3fv(u.uSunC, c.sole); if (u.uAmb) gl.uniform3fv(u.uAmb, c.amb.map(v => v * (1 - .45 * c.notte * V.lon))); if (u.uFog) gl.uniform3fv(u.uFog, c.oriz.map(v => v / 255)); if (u.uExp) gl.uniform1f(u.uExp, mix(.66, .95, c.notte));
  if (u.uF) gl.uniform4f(u.uF, V.d * mix(5.2, 2.5, V.lon), V.vis, orologio, 1 - c.notte); if (u.uSM) gl.uniformMatrix4fv(u.uSM, false, V.sm); if (u.uS2) gl.uniform4f(u.uS2, 1 / SHN, .0011, V.sr * .0022, 0); if (u.uN) gl.uniform4f(u.uN, c.notte, mix(.11, .55, V.lon), V.accese, V.lon); return p; }
function celle(omb) { const o = [], rag = omb ? V.d * 3.4 : V.vis + .5; for (let j = 0; j < CL; j++) for (let i = 0; i < CL; i++) { const x0 = OX + i * CK, y0 = OY + j * CK, dx = clamp(cam.x, x0, x0 + CK) - cam.x, dy = clamp(cam.y, y0, y0 + CK) - cam.y; if (Math.hypot(dx, dy) > rag) continue; if (!omb) { let av = false; for (const [a, b] of [[0, 0], [CK, 0], [0, CK], [CK, CK]]) if ((x0 + a - V.e[0]) * V.f[0] + (y0 + b - V.e[1]) * V.f[1] > 0) av = true; if (!av) continue; } o.push(j * CL + i); } return o; }
const crescita = p => clamp((orologio - p.t0) * .55, 0, 99);
function case_(ps, pm, pt, pp, omb) {
  const r = V.d < 9 ? Math.min(1, quanti + .25) : quanti, p = uni(ps, omb); gl.uniform1f(p.u.uLar, mix(1, 2.5, Math.pow(V.lon, 1.5))); const cel = V.d < 9 ? celle(omb) : null; pezzi.forEach((z, k) => { if (k >= Math.max(1, Math.round(r * 4))) return; gl.uniform4f(p.u.uG, V.zt, crescita(z), orologio, omb ? 1 : 0); gl.bindVertexArray(z.vao); gl.bindBuffer(gl.ARRAY_BUFFER, z.bi); const vai = (a, n) => { gl.vertexAttribPointer(2, 2, gl.UNSIGNED_SHORT, true, 8, a * 8); gl.vertexAttribPointer(3, 4, gl.UNSIGNED_BYTE, true, 8, a * 8 + 4); gl.drawArraysInstanced(gl.TRIANGLES, 0, CUBO.n, n); };
    if (!cel) vai(0, z.n); else for (const c of cel) { const a = z.conta[c], n = z.conta[c + 1] - a; if (n) vai(a, n); } });
  if (V.d > 9) return; const att_ = [...tess.values()].filter(t => t.vM && t.st > .01); if (!att_.length) return; const rz = t => { const q = t.st; return 1 - Math.exp(-3.4 * q) * Math.cos(4.4 * q); };
  let q = uni(pm, omb); for (const t of att_) { gl.uniform3f(q.u.uT, t.x, t.y, rz(t)); gl.bindVertexArray(t.vM); gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, t.nM); }
  q = uni(pt, omb); for (const t of att_) { gl.uniform3f(q.u.uT, t.x, t.y, rz(t)); gl.bindVertexArray(t.vT); gl.drawElements(gl.TRIANGLES, t.nT, gl.UNSIGNED_INT, 0); }
  q = uni(pp, omb); for (const t of att_) if (t.nP) { gl.uniform1f(q.u.uK, clamp(t.st, 0, 1) * 1.15); gl.bindVertexArray(t.vP); gl.drawArraysInstanced(gl.TRIANGLES, 0, PINO.n, t.nP); }
}
function ombre() { const r = V.d * mix(1.55, 1.15, V.lon), k = V.sun, c = [cam.x + V.f[0] * r * .45, cam.y + V.f[1] * r * .45, V.tz], D = r * 4, m = guarda([c[0] + k[0] * D, c[1] + k[1] * D, c[2] + k[2] * D], c, [0, 0, 1]), n = .1, f = D * 2, o = new Float32Array([1 / r, 0, 0, 0, 0, 1 / r, 0, 0, 0, 0, -2 / (f - n), 0, 0, 0, -(f + n) / (f - n), 1]);
  V.sm = mul(o, m); V.sr = r / SHN * 2; ultimaOmbra = {sm: V.sm, sr: V.sr, x: cam.x, y: cam.y, d: V.d, al: V.al, yaw: Math.atan2(V.f[0], V.f[1])};
  gl.bindFramebuffer(gl.FRAMEBUFFER, fbo); gl.viewport(0, 0, SHN, SHN); gl.clear(gl.DEPTH_BUFFER_BIT); gl.activeTexture(gl.TEXTURE5); gl.bindTexture(gl.TEXTURE_2D, null); gl.enable(gl.POLYGON_OFFSET_FILL); gl.polygonOffset(2, 3); case_(P.oScat, P.oMuro, P.oTetto, P.oPino, V.sm); gl.disable(gl.POLYGON_OFFSET_FILL); gl.bindTexture(gl.TEXTURE_2D, tSh); gl.bindFramebuffer(gl.FRAMEBUFFER, null); }

function disegna(dt) {
  orologio += dt; fotog++; vista();
  const s = sole(minuti), c = luce(s.al); V.col = c; V.al = s.al; V.ora = s.ora; V.ep = V.e; V.vis = Math.sqrt(2 * Math.max(V.e[2] - V.tz, .05) * V.R) * 1.55 + V.d * .9;
  const h = Math.max(s.al, 9) * PI / 180, az = s.al > -4 ? s.az : -2.3, el = s.al > -4 ? Math.max(h, mix(.16, .30, V.lon)) : .75; V.sun = [Math.sin(az) * Math.cos(el), Math.cos(az) * Math.cos(el), Math.sin(el)];
  const oh = V.ora / 60; V.accese = oh >= 16 && oh < 23 ? .38 : oh >= 23 || oh < 1 ? .22 : oh < 5.5 ? .07 : .26;
  let cambia = false; for (const t of tess.values()) if (t.vM && t.st < 3) { if (V.d < 9 || t.st > 0) { t.st = Math.min(3, t.st + dt * .95); cambia = true; } }
  if (cambia || stato.sporco) { stato.fill(0); for (const t of tess.values()) if (t.vM) stato[t.ty * NT + t.tx] = V.d > 9 ? 0 : clamp(t.st * 1.7, 0, 1) * 255; gl.activeTexture(gl.TEXTURE4); gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, NT, NT, gl.RED, gl.UNSIGNED_BYTE, stato); stato.sporco = V.d > 9 ? false : cambia; }
  if ((V.d > 9) !== stato.lont) { stato.lont = V.d > 9; stato.sporco = true; }
  const u = ultimaOmbra, cresce = pezzi.some(z => orologio - z.t0 < 9); if (dem && (!u.sm || ombreVecchie || Math.hypot(u.x - cam.x, u.y - cam.y) > V.d * .16 || Math.abs(Math.log(u.d / V.d)) > .10 || Math.abs(u.al - V.al) > .4 || ((cambia || cresce) && fotog % 3 === 0) || Math.abs(Math.sin((u.yaw - Math.atan2(V.f[0], V.f[1])) / 2)) > .16)) { ombre(); ombreVecchie = false; } V.sm = ultimaOmbra.sm; V.sr = ultimaOmbra.sr;
  gl.viewport(0, 0, cv.width, cv.height); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT); if (!dem || !V.sm) return;
  gl.enable(gl.DEPTH_TEST); gl.disable(gl.CULL_FACE); gl.disable(gl.BLEND);
  case_(P.scat, P.muro, P.tetto, P.pino, null);
  let p = uni(P.terra); gl.uniform1f(p.u.uR, V.vis * 1.05); gl.bindVertexArray(TER.vao); gl.drawElements(gl.TRIANGLES, TER.n, gl.UNSIGNED_SHORT, 0);
  if (graVao) { const lz = Math.max(.022, V.d * .0021); p = uni(P.gra); gl.uniform1f(p.u.uLz, lz); gl.bindVertexArray(graVao); gl.drawArrays(gl.TRIANGLE_STRIP, 0, graN);
    gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false); p = uni(P.auto); gl.uniform3f(p.u.uA, lz, Hh * .012 * Math.max(1, V.d * .12), dpr); gl.bindVertexArray(VSEQ); gl.drawArrays(gl.POINTS, 0, NAUTO);
    /* gli storni di Roma, al tramonto d'inverno */ const me = new Date().getMonth(), op = (me > 8 || me < 2) ? clamp(1 - Math.abs(V.al - 1) / 6, 0, 1) * clamp(V.d < 6 ? 1 : 0, 0, 1) : 0; if (op > .02) { p = uni(P.stor); gl.uniform1f(p.u.uOp, op * .85); gl.uniform4f(p.u.uV, cam.x + V.f[0] * V.d * .5, cam.y + V.f[1] * V.d * .5, V.d * .34, V.tz + V.d * .30); gl.drawArrays(gl.POINTS, 0, NSTOR); }
    gl.depthMask(true); gl.disable(gl.BLEND); }
  gl.bindVertexArray(null);
}
/* ---------- voli ---------- */
const LONT = () => ({x: W < Hh ? -3.4 : -3.8, y: W < Hh ? -4 : -4.2, d: W < Hh ? 29 : 21.5, p: W < Hh ? 27 : 24, yaw: .74});
const VIC = () => ({d: W < Hh ? .80 : .84, p: W < Hh ? 23 : 20});
function vola(a, sec) { const da = {...cam}; da.yaw += giro.yaw; giro.yaw = 0; giro.p = 0; const v = {...cam, ...a}; let dy = (v.yaw - da.yaw) % (2 * PI); if (dy > PI) dy -= 2 * PI; if (dy < -PI) dy += 2 * PI; v.yaw = da.yaw + dy; const L = Math.hypot(v.x - da.x, v.y - da.y), su = Math.max(0, Math.log(clamp(L * 1.15, .1, 26) / Math.max(da.d, v.d))); volo = {da, a: v, t: 0, T: sec || clamp(2.6 + su * .9 + Math.abs(Math.log(da.d / v.d)) * .75, 2.6, 7), su}; return new Promise(ok => volo.ok = ok); }
function passo(dt) { if (!volo) return; volo.t += dt; const q = clamp(volo.t / volo.T, 0, 1), k = ease(q), {da, a, su} = volo; const ld = mix(Math.log(da.d), Math.log(a.d), k) + su * Math.pow(Math.sin(PI * smooth(q)), 1.2); cam.d = Math.exp(ld);
  /* ci si sposta quando si è in alto */ let g = k; if (da.d > a.d * 4) g = 1 - Math.pow(1 - k, 3.4); else if (a.d > da.d * 4) g = Math.pow(k, 3.4); cam.x = mix(da.x, a.x, g); cam.y = mix(da.y, a.y, g); cam.p = mix(da.p, a.p, k); cam.yaw = mix(da.yaw, a.yaw, k); if (q >= 1) { const ok = volo.ok; volo = null; ok && ok(); } }
function misura() { const r = cv.getBoundingClientRect(); W = Math.max(1, r.width); Hh = Math.max(1, r.height); cv.width = Math.round(W * dpr); cv.height = Math.round(Hh * dpr); }
function libera() { const l = [...tess.entries()].filter(([, t]) => t.vM).sort((a, b) => b[1].uso - a[1].uso); for (const [k, t] of l.slice(10)) { t.b.forEach(b => gl.deleteBuffer(b)); [t.vM, t.vT, t.vP].forEach(v => gl.deleteVertexArray(v)); tess.delete(k); stato.sporco = true; } }

async function carica(avanza) {
  let fatti = 0; const u = p => p.then(v => (avanza && avanza(++fatti / 7), v));
  const [q, a, v, d, g, i, c0] = await Promise.all([u(bin('quota.bin')), u(img('acqua.webp')), u(img('verde.webp')), u(img('densita.webp')), u(fetch(base + 'gra.json').then(r => r.json())), u(fetch(base + 'tessere.json').then(r => r.json())), u(bin('citta0.bin'))]);
  dem = Float32Array.from(new Uint16Array(q), x => x / 50); tex(0, 512, 512, gl.R16F, gl.RED, gl.FLOAT, dem, gl.LINEAR);
  acqua = grigi(a); verde = grigi(v); dens = grigi(d); [[1, acqua], [2, verde], [3, dens]].forEach(([n, m]) => tex(n, m.w, m.h, gl.R8, gl.RED, gl.UNSIGNED_BYTE, m.d, gl.LINEAR)); indice = new Set(i);
  const n = g.length, G = new Float32Array(n * 2), st = []; g.forEach((p, k) => { G[k * 2] = p[0] / 1000; G[k * 2 + 1] = p[1] / 1000; }); tex(6, n, 1, gl.RG32F, gl.RG, gl.FLOAT, G, gl.NEAREST);
  for (let k = 0; k <= n; k++) { const i0 = (k + n - 1) % n, i1 = (k + 1) % n, j = k % n, dx = G[i1 * 2] - G[i0 * 2], dy = G[i1 * 2 + 1] - G[i0 * 2 + 1], l = Math.hypot(dx, dy) || 1; for (const s of [-1, 1]) st.push(G[j * 2], G[j * 2 + 1], dy / l, -dx / l, s); }
  graVao = gl.createVertexArray(); gl.bindVertexArray(graVao); buf(new Float32Array(st)); att(0, 2, gl.FLOAT, false, 20, 0); att(1, 3, gl.FLOAT, false, 20, 8); gl.bindVertexArray(null); graN = st.length / 5;
  aggiungi(c0); pronta = true;
  (async () => { for (let k = 1; k < 4; k++) { if (quanti * 4 <= k) break; try { aggiungi(await bin('citta' + k + '.bin')); } catch (e) { break; } } })();
}
return {gl, cam, giro, carica, disegna, passo, vola, prepara, libera, misura, proietta, quota, sole, luce, LONT, VIC, tess,
  get V() { return V; }, get volo() { return volo; }, ferma() { volo = null; }, get W() { return W; }, get H() { return Hh; }, set dpr(v) { dpr = v; misura(); }, get dpr() { return dpr; }, set quanti(v) { quanti = v; ombreVecchie = true; }, get quanti() { return quanti; }, set minuti(v) { minuti = v; }, get minuti() { return minuti; }, get pronta() { return pronta; }, orologio(v) { orologio = v; }, edificiVicini(x, y) { return vicine(x, y).reduce((s, [, i, j]) => { const t = tess.get(i + '_' + j); return s + (t && t.edifici || 0); }, 0); }};
}
