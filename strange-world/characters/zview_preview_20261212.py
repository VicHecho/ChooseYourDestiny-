import sys, math, io, subprocess, struct, numpy as np, trimesh
from PIL import Image
def render(path, yaw, pitch, focus_y, span, size=420):
    m=trimesh.util.concatenate(trimesh.load(path,force='scene').dump())
    lo,hi=m.vertices.min(0),m.vertices.max(0); H=hi[1]-lo[1]
    vc=m.visual.to_color().vertex_colors[:,:3].astype(float); fc=vc[m.faces].mean(1)
    c=np.array([(lo[0]+hi[0])/2, lo[1]+focus_y*H, (lo[2]+hi[2])/2])
    a,b=math.radians(yaw),math.radians(pitch)
    Ry=np.array([[math.cos(a),0,math.sin(a)],[0,1,0],[-math.sin(a),0,math.cos(a)]])
    Rx=np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])
    R=Rx@Ry; p=(m.vertices-c)@R.T; n=m.face_normals@R.T
    s=size/(span*H); sx=p[:,0]*s+size/2; sy=-p[:,1]*s+size/2
    sh=np.clip(0.35+0.65*np.abs(n[:,2]),0.2,1); col=np.clip(fc*sh[:,None],0,255)
    tri=np.stack([sx,sy,p[:,2]],1)[m.faces].reshape(len(m.faces),9)
    buf=np.hstack([tri,col]).astype(np.float32)
    out=subprocess.run(['/tmp/zrender',str(size),str(size)],input=struct.pack('i',len(buf))+buf.tobytes(),capture_output=True).stdout
    return Image.open(io.BytesIO(out))
if __name__=='__main__':
    dst=sys.argv[1]; views=[(0,0,0.5,1.05),(35,0,0.5,1.05),(90,0,0.5,1.05),(180,0,0.5,1.05),(0,0,0.2,0.45),(20,-25,0.2,0.45)]
    rows=[]
    for path in sys.argv[2:]:
        r=Image.new('RGB',(420*len(views),420))
        for k,v in enumerate(views): r.paste(render(path,*v),(k*420,0))
        rows.append(r)
    out=Image.new('RGB',(420*len(views),420*len(rows)))
    for i,r in enumerate(rows): out.paste(r,(0,i*420))
    out.save(dst)
