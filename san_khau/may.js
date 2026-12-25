// Máy dựng "Sân khấu giấy": three.js + hậu kì điện ảnh (độ mờ nền, loé sáng, che khuất, chỉnh màu, hạt phim).
import * as T from 'three';
import { kep, em, tron } from './but.js';
export { T };
// Bóng đổ 5 mẫu xoay ngẫu nhiên theo điểm ảnh: mềm mà nhanh (máy dựng không có card đồ hoạ)
{ const k = 'shadowmap_pars_fragment', a = T.ShaderChunk[k], c = 'shadow = texture2DCompare( shadowMap, shadowCoord.xy, shadowCoord.z );', i = a.lastIndexOf(c); if (i < 0) throw new Error('đổi bản three: vá lại bóng'); T.ShaderChunk[k] = a.slice(0, i) + `{ float an = 6.2832*fract(52.9829*fract(dot(floor(gl_FragCoord.xy),vec2(.06711,.00584)))); vec2 q = vec2(cos(an),sin(an))*shadowRadius/shadowMapSize; shadow = .28*texture2DCompare(shadowMap,shadowCoord.xy,shadowCoord.z)+.18*(texture2DCompare(shadowMap,shadowCoord.xy+q,shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy-q,shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy+vec2(-q.y,q.x)*.6,shadowCoord.z)+texture2DCompare(shadowMap,shadowCoord.xy+vec2(q.y,-q.x)*.6,shadowCoord.z)); }` + a.slice(i + c.length); }
// vật liệu: mặt mờ (Lambert); đồ bóng (sơn, vàng, nước) thêm ánh loé Phong
export const vl = (o = {}) => { const { roughness: r = .85, metalness, envMapIntensity, ...k } = o; return r < .5 ? new T.MeshPhongMaterial({ ...k, shininess: 14 + 120 * (.5 - r), specular: new T.Color(.5, .47, .4).multiplyScalar(1.1 - r) }) : new T.MeshLambertMaterial(k); };
const FS = `varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}`;
export class May {
  constructor(cv, W0 = 1080, H0 = 1920, tiLe = window.TILE || 5 / 6) {
    const W = Math.round(W0 * tiLe / 4) * 4, H = Math.round(H0 * tiLe / 4) * 4; this.W = W; this.H = H; const r = this.r = new T.WebGLRenderer({ canvas: cv, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
    r.setPixelRatio(1); r.setSize(window.NGUYEN ? W0 : W, window.NGUYEN ? H0 : H, false); r.shadowMap.enabled = true; r.shadowMap.type = T.BasicShadowMap; r.toneMapping = T.NoToneMapping; r.outputColorSpace = T.LinearSRGBColorSpace;
    const rt = (w, h, o = {}) => new T.WebGLRenderTarget(w, h, { type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter, ...o });
    this.goc = rt(W, H, { samples: window.MAU ?? 0, depthBuffer: true }); this.goc.depthTexture = new T.DepthTexture(W, H, T.UnsignedIntType);
    const w2 = W >> 1, h2 = H >> 1, w4 = W >> 2, h4 = H >> 2; this.nua = rt(w2, h2); this.nua2 = rt(w2, h2); this.b1 = rt(w4, h4); this.b2 = rt(w4, h4);
    this.cam2 = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new T.Mesh(new T.PlaneGeometry(2, 2)); this.s2 = new T.Scene(); this.s2.add(this.q);
    const U = o => Object.fromEntries(Object.entries(o).map(([k, v]) => [k, { value: v }])); const m = (u, f) => new T.ShaderMaterial({ uniforms: U(u), vertexShader: FS, fragmentShader: 'varying vec2 v;' + f, depthTest: false, depthWrite: false });
    const Z = `uniform sampler2D tz;uniform float n,f;float Zs(vec2 p){float d=texture2D(tz,p).x*2.-1.;return 2.*n*f/(f+n-d*(f-n));}`;
    // nửa cỡ: màu + độ mờ (a)
    this.mCoc = m({ tc: null, tz: null, n: .1, f: 200, net: 6, khau: 1, px: new T.Vector2(1 / W, 1 / H) }, Z + `uniform sampler2D tc;uniform vec2 px;uniform float net,khau;void main(){vec3 c=(texture2D(tc,v+px*vec2(-.5,-.5)).rgb+texture2D(tc,v+px*vec2(.5,.5)).rgb+texture2D(tc,v+px*vec2(-.5,.5)).rgb+texture2D(tc,v+px*vec2(.5,-.5)).rgb)*.25;c=min(c,vec3(3.));float z=Zs(v);float k=clamp((abs(z-net)/z*khau-.045),0.,1.);k*=1.-.75*smoothstep(26.,30.,z);gl_FragColor=vec4(c,z<net?-k*.8:k);}`);
    let taps = ''; for (let i = 0; i < 26; i++) { const a = i * 2.39996, rr = Math.sqrt((i + .5) / 26); taps += `s(vec2(${(Math.cos(a) * rr).toFixed(4)},${(Math.sin(a) * rr).toFixed(4)}));`; }
    this.mMo = m({ tc: null, R: 17, px: new T.Vector2(1 / w2, 1 / h2) }, `uniform sampler2D tc;uniform float R;uniform vec2 px;vec4 A;vec3 S;float w,k0,km;mat2 xo;void s(vec2 o){float l=length(o);o=xo*o;vec4 q=texture2D(tc,v+o*px*R);float e=q.a>A.a+.02?min(abs(q.a),k0):abs(q.a);float ok=smoothstep(l-.07,l+.07,e)*step(.03,e);S+=q.rgb*ok;w+=ok;if(q.a<-.03)km=max(km,abs(q.a)*ok);}void main(){float an=6.2832*fract(52.9829*fract(dot(floor(gl_FragCoord.xy),vec2(.06711,.00584))));xo=mat2(cos(an),sin(an),-sin(an),cos(an));A=texture2D(tc,v);k0=abs(A.a);S=A.rgb*.3;w=.3;km=k0;${taps}gl_FragColor=vec4(S/w,clamp(max(k0,km*.85),0.,1.));}`);
    this.mSang = m({ tc: null }, `uniform sampler2D tc;void main(){vec3 c=texture2D(tc,v).rgb;float l=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.95,1.9,l),1.);}`);
    this.mNhoe = m({ tc: null, d: new T.Vector2() }, `uniform sampler2D tc;uniform vec2 d;void main(){vec3 c=texture2D(tc,v).rgb*.2;for(int i=1;i<7;i++){float g=exp(-float(i*i)/14.)*.16;c+=(texture2D(tc,v+d*float(i)*1.6).rgb+texture2D(tc,v-d*float(i)*1.6).rgb)*g;}gl_FragColor=vec4(c,1.);}`);
    let ao = ''; for (let i = 0; i < 7; i++) { const a = i * 2.39996, rr = Math.sqrt((i + .6) / 7); ao += `o(vec2(${(Math.cos(a) * rr).toFixed(4)},${(Math.sin(a) * rr).toFixed(4)}));`; }
    this.mCuoi = m({ tc: null, tm: null, tb: null, tz: null, n: .1, f: 200, loe: .7, toi_: .32, sac: 1.12, tuong: 1.06, am: new T.Color(1, 1, 1), bong: new T.Color(0, 0, 0), sangT: 1, t: 0, den: 0, trang: 0, fv: 1, ao: .8, px: new T.Vector2(1 / W, 1 / H) },
      Z + `uniform sampler2D tc,tm,tb;uniform float loe,toi_,sac,tuong,sangT,t,den,trang,fv,ao;uniform vec3 am,bong;uniform vec2 px;float O,z0;
      float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+t*3.7)*43758.5453);}
      void o(vec2 d){float R=.34*fv/z0;float z=Zs(v+d*R*vec2(px.x/px.y,1.));float dz=z0-z;O+=smoothstep(.02,.16,dz)*(1.-smoothstep(.35,.8,dz));}
      vec3 A(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
      void main(){vec3 c=texture2D(tc,v).rgb;vec3 nb=(texture2D(tc,v+vec2(px.x,0.)).rgb+texture2D(tc,v-vec2(px.x,0.)).rgb+texture2D(tc,v+vec2(0.,px.y)).rgb+texture2D(tc,v-vec2(0.,px.y)).rgb)*.25;c=max(c+clamp(c-nb,-.12,.12)*.45,0.);z0=Zs(v);O=0.;if(ao>0.&&z0<60.){${ao}}c*=1.-ao*min(O/7.*1.5,.75);vec4 m=(texture2D(tm,v+px*vec2(2.,.7))+texture2D(tm,v+px*vec2(-.7,2.))+texture2D(tm,v+px*vec2(-2.,-.7))+texture2D(tm,v+px*vec2(.7,-2.)))*.25;c=mix(c,m.rgb,smoothstep(.03,.2,m.a));c+=texture2D(tb,v).rgb*loe;
      c*=sangT*am;c=A(c*.82);float l=dot(c,vec3(.299,.587,.114));c=mix(vec3(l),c,sac);c=mix(vec3(.5),c,tuong);c+=bong*(1.-l)*(1.-l);
      vec2 p=v-vec2(.5,.52);c*=1.-toi_*smoothstep(.16,.72,dot(p*vec2(1.,.9),p*vec2(1.,.9))*2.1);c=pow(max(c,0.),vec3(1./2.2));c+=(h(v*937.)-.5)*.02;c=mix(c,vec3(1.),trang);c*=1.-den;gl_FragColor=vec4(c,1.);}`);
  }
  pas(mat, ra) { this.q.material = mat; this.r.setRenderTarget(ra); this.r.render(this.s2, this.cam2); }
  chup(sc, cam, o) {
    const r = this.r, z = this.goc.depthTexture; r.setRenderTarget(this.goc); r.render(sc, cam);
    const S = (m, k) => { for (const a in k) m.uniforms[a].value = k[a]; };
    S(this.mCoc, { tc: this.goc.texture, tz: z, n: cam.near, f: cam.far, net: o.net, khau: o.khau }); this.pas(this.mCoc, this.nua);
    S(this.mMo, { tc: this.nua.texture, R: o.moR ?? 17 }); this.pas(this.mMo, this.nua2);
    S(this.mSang, { tc: this.nua.texture }); this.pas(this.mSang, this.b1);
    for (const k of [1, 2.2]) { S(this.mNhoe, { tc: this.b1.texture, d: new T.Vector2(k * 4 / this.W, 0) }); this.pas(this.mNhoe, this.b2); S(this.mNhoe, { tc: this.b2.texture, d: new T.Vector2(0, k * 4 / this.H) }); this.pas(this.mNhoe, this.b1); }
    S(this.mCuoi, { tc: this.goc.texture, tm: this.nua2.texture, tb: this.b1.texture, tz: z, n: cam.near, f: cam.far, fv: 1 / Math.tan(cam.fov * Math.PI / 360), ...o.mau }); this.mCuoi.uniforms.t.value = o.t; this.pas(this.mCuoi, null);
  }
}

// ----------------------------------------------------------------- một cảnh quay
export class Canh {
  constructor(may, lich, i, kho) {
    this.may = may; this.L = T; this.lich = lich; this.i = i; this.kho = kho; this.t0 = lich.canh[i]; this.t1 = lich.canh[i + 1] ?? lich.dai; this.T = this.t1 - this.t0; this.t = 0; this.u = 0;
    const s = this.s = new T.Scene(); this.moi = []; this.giay_ = []; this.c = new T.PerspectiveCamera(30, may.W / may.H, .1, 200);
    this.mau = { loe: .7, toi_: .32, sac: 1, tuong: 1.03, sangT: 1.14, den: 0, trang: 0, ao: .75, am: new T.Color(1.02, 1, .97), bong: new T.Color(.012, .008, .02) }; this.nhin = new T.Vector3(); this.moR = 17; this.nang();
    this.quay({});
  }
  them(o) { this.s.add(o); return o; }
  // ánh sáng: nắng (chủ), trời/đất (nền), ven (viền sau lưng)
  nang({ mau = '#ffe2b0', manh = 3.4, tu = [5, 9, 6], troi = '#bcd8ff', dat = '#8a6a48', nen = .85, ven = '#ffd9a0', venM = 1.1, r = 7, tam = [0, 0, 0], sm = 2048 } = {}) {
    if (this.den) this.den.forEach(x => this.s.remove(x)); const d = new T.DirectionalLight(mau, manh); d.position.set(tam[0] + tu[0], tam[1] + tu[1], tam[2] + tu[2]); d.target.position.set(...tam); d.castShadow = true; d.shadow.mapSize.set(sm, sm); const k = d.shadow.camera; k.left = k.bottom = -r; k.right = k.top = r; k.near = .5; k.far = 50; d.shadow.bias = -.0006; d.shadow.normalBias = .03; d.shadow.radius = 2.6;
    const h = new T.HemisphereLight(troi, dat, nen * 2.75); const v = new T.DirectionalLight(ven, venM); v.position.set(-tu[0], tu[1] * .6, -tu[2] - 3); this.den = [d, h, v, d.target]; this.den.forEach(x => this.s.add(x)); this.mt = d; return this;
  }
  troi(dai = ['#8fc3dc', '#d8ebe6', '#f7e8c6'], suong = null, gan = 14, xa = 55) {
    const cv = document.createElement('canvas'); cv.width = 8; cv.height = 512; const g = cv.getContext('2d'), gr = g.createLinearGradient(0, 0, 0, 512); dai.forEach((c, i) => gr.addColorStop(i / (dai.length - 1), c)); g.fillStyle = gr; g.fillRect(0, 0, 8, 512);
    const x = new T.CanvasTexture(cv); x.colorSpace = T.SRGBColorSpace; this.s.background = x; this.s.backgroundIntensity = 1.05; if (suong !== 0) this.s.fog = new T.Fog(suong || dai.at(-1), gan, xa); return this;
  }
  // máy quay: tu→den, nhin→nhinDen; dap: giật phóng nhẹ ngay khi cắt; net: khoảng lấy nét (mặc định = điểm nhìn)
  quay({ tu = [0, 1.6, 7], den = null, nhin = [0, 1.1, 0], nhinDen = null, fov = 32, fovDen = null, net = null, netDen = null, khau = .8, dap = .05, rung = 1, em: E = 'ra', nghieng = 0 }) { this.q = { tu, den: den || tu, nhin, nhinDen: nhinDen || nhin, fov, fovDen: fovDen ?? fov, net, netDen, khau, dap, rung, E, nghieng }; return this; }
  nham({ x = 0, y = 1, z = 0, w = 2.6, xDen = x, yDen = y, wDen = w * .93, yaw = 0, yawDen = yaw * .6, cao = .1, caoDen = cao, fov = 38, dat = .455, ...o }) {
    const f = (x, y, w, a, b) => { const h = w / .5625, d = h / 2 / Math.tan(fov * Math.PI / 360), n = [x, y - (.5 - dat) * h, z]; return [[n[0] + d * Math.sin(a) * Math.cos(b), n[1] + d * Math.sin(b), z + d * Math.cos(a) * Math.cos(b)], n, d]; }; const A = f(x, y, w, yaw, cao), B = f(xDen, yDen, wDen, yawDen, caoDen); return this.quay({ tu: A[0], den: B[0], nhin: A[1], nhinDen: B[1], fov, net: A[2], netDen: B[2], ...o });
  }
  lac(t0, manh = .12, tat = .35) { (this.lacs ??= []).push([t0, manh, tat]); }
  // thời điểm (giây trong cảnh) từ `w` được nói – để động tác rơi đúng chữ
  khi(w, lan = 0) { const q = this.lich.tu.filter(x => x.a >= this.t0 - .15 && x.a < this.t1 && x.w.toLowerCase().replace(/[.,!?…:]/g, '') === w.toLowerCase()); return q[lan] ? q[lan].a - this.t0 : this.T * .5; }
  tieng(ten) { const q = this.lich.tieng.find(x => x[1] === ten && x[0] >= this.t0 - .15 && x[0] < this.t1 + .1); return q ? q[0] - this.t0 : null; }
  mieng(ng) { const t = this.t0 + this.t; for (const [a, e] of this.lich.mieng[ng] || []) { const k = (t - a) * 30; if (k >= 0 && k < e.length) return e[k | 0]; } return 0; }
  buoc(t) {
    this.t = t; this.u = kep(t / this.T); const q = this.q, c = this.c; let k = q.E === 'deu' ? this.u : q.E === 'em' ? em(this.u) : 1 - (1 - this.u) ** 2.2; for (const f of this.moi) f(t, this.u, this.T);
    const L = (a, b) => a.map((x, i) => tron(x, b[i], k)), p = L(q.tu, q.den), n = L(q.nhin, q.nhinDen); let lx = 0, ly = 0; for (const [a, m, d] of this.lacs || []) if (t >= a) { const e = m * Math.exp(-(t - a) / d * 3); lx += e * Math.sin((t - a) * 71); ly += e * Math.cos((t - a) * 57); }
    const w = .012 * q.rung, tt = this.t0 + t; p[0] += w * Math.sin(tt * 1.3) + lx; p[1] += w * .8 * Math.sin(tt * 1.9 + 1) + ly; n[0] += w * .6 * Math.sin(tt * 1.1 + 2) + lx * .6; n[1] += w * .5 * Math.sin(tt * 1.6) + ly * .6;
    c.fov = tron(q.fov, q.fovDen, k) * (1 + q.dap * Math.exp(-t * 9)); c.position.set(...p); c.up.set(Math.sin(q.nghieng), Math.cos(q.nghieng), 0); c.lookAt(...n); c.updateProjectionMatrix(); c.updateMatrixWorld();
    const net = q.net == null ? Math.hypot(p[0] - n[0], p[1] - n[1], p[2] - n[2]) : tron(q.net, q.netDen ?? q.net, em(this.u * 1.6)); for (const g of this.giay_) g.quayMat(c, t);
    this.may.chup(this.s, c, { net, khau: q.khau, t: tt, mau: this.mau, moR: this.moR });
  }
  huy() { this.s.traverse(o => { if (o.geometry && !o.geometry.userData.chung) o.geometry.dispose(); if (o.userData.huyTex) o.userData.huyTex.dispose(); if (o.isInstancedMesh) o.dispose(); }); this.s.background?.dispose?.(); this.den[0].shadow.map?.dispose(); }
}
