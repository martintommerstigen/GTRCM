use eframe::egui::Pos2;

#[derive(Clone, Copy)]
pub struct Vec3 {
    pub x:f32,
    pub y:f32,
    pub z:f32
}

impl Vec3 {

    pub fn add(self, o:Vec3)->Vec3{
        Vec3{x:self.x+o.x,y:self.y+o.y,z:self.z+o.z}
    }

    pub fn sub(self, o:Vec3)->Vec3{
        Vec3{x:self.x-o.x,y:self.y-o.y,z:self.z-o.z}
    }

    pub fn mul(self,s:f32)->Vec3{
        Vec3{x:self.x*s,y:self.y*s,z:self.z*s}
    }

    pub fn dot(self,o:Vec3)->f32{
        self.x*o.x+self.y*o.y+self.z*o.z
    }

}

pub struct Camera{
    pub pos:Vec3,
    pub yaw:f32,
    pub pitch:f32,
}

impl Camera{

    pub fn new()->Self{
        Self{
            pos:Vec3{x:0.0,y:800.0,z:1200.0},
            yaw:-1.5,
            pitch:-0.4
        }
    }

    pub fn basis(&self)->(Vec3,Vec3,Vec3){

        let (sy,cy)=self.yaw.sin_cos();
        let (sp,cp)=self.pitch.sin_cos();

        let forward=Vec3{x:sy*cp,y:sp,z:cy*cp};
        let right=Vec3{x:cy,y:0.0,z:-sy};
        let up=Vec3{
            x:right.y*forward.z-right.z*forward.y,
            y:right.z*forward.x-right.x*forward.z,
            z:right.x*forward.y-right.y*forward.x,
        };

        (forward,right,up)
    }

    pub fn project(&self,p:Vec3,center:Pos2)->Option<(Pos2,f32)>{

        let (f,r,u)=self.basis();

        let rel=p.sub(self.pos);

        let depth=rel.dot(f);

        if depth<1.0{
            return None;
        }

        let scale=900.0/depth;

        let x=rel.dot(r)*scale;
        let y=rel.dot(u)*scale;

        Some((Pos2{x:center.x+x,y:center.y-y},scale))
    }

}