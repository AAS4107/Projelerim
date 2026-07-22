fn main(){
let a:Vec<String>=std::env::args().collect();if a.len()<4{return;};
let s1:f64=a[1].parse().unwrap_or(0.0);let s2:f64=a[2].parse().unwrap_or(0.0);
match a[3].as_str(){"+"=>println!("{}",s1+s2),"-"=>println!("{}",s1-s2),"*"=>println!("{}",s1*s2),"/"=>if s2!=0.0{println!("{}",s1/s2)}else{println!("Hata")},_=>{}}
}