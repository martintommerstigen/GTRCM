use crate::camera::Vec3;
use crate::snapshot::WorldSnapshot;

pub struct Layout{
    pub points:Vec<Vec3>
}

impl Layout{

    pub fn new()->Self{
        Self{points:Vec::new()}
    }

    pub fn update(&mut self,s:&WorldSnapshot){

        self.points.clear();

        for (i,node) in s.nodes.iter().enumerate(){

            let center=Vec3{
                x:node.position.x*1000.0-500.0,
                y:node.mean_coherence*900.0,
                z:i as f32*400.0
            };

            for (idx,_) in node.entities.iter().enumerate(){

                let r=(idx as f32).sqrt()*8.0;
                let t=idx as f32*2.399963;

                let p=Vec3{
                    x:center.x+r*t.cos(),
                    y:center.y,
                    z:center.z+r*t.sin()
                };

                self.points.push(p);
            }
        }
    }

}