export type Product={slug:string;title:string;brand:string;category:string;price:number;oldPrice?:number;rating:number;stock:number;image:string;description:string;tags:string[]};
export const categories=['Electronics','Home','Beauty','Fashion','Sports','Auto','Kids','Office'];
export const products:Product[]=[
{slug:'sonicpods-pro',title:'SonicPods Pro ANC',brand:'Auraline',category:'Electronics',price:89,oldPrice:129,rating:4.8,stock:340,image:'https://images.unsplash.com/photo-1606220945770-b5b6c2c55bf1?auto=format&fit=crop&w=1200&q=80',description:'Premium noise-cancelling earbuds with low-latency gaming mode, wireless charging and multilingual dropship-ready content.',tags:['audio','bestseller','ai-recommended']},
{slug:'luma-smart-lamp',title:'Luma Smart Ambient Lamp',brand:'NordHaus',category:'Home',price:54,oldPrice:79,rating:4.7,stock:512,image:'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?auto=format&fit=crop&w=1200&q=80',description:'Matter-ready ambient lamp with adaptive scenes, energy reporting and automated supplier inventory sync.',tags:['smart-home','new']},
{slug:'terrafit-bottle',title:'TerraFit Thermal Bottle',brand:'Peakly',category:'Sports',price:32,rating:4.9,stock:890,image:'https://images.unsplash.com/photo-1602143407151-7111542de6e8?auto=format&fit=crop&w=1200&q=80',description:'Double-wall stainless bottle with retail-grade SEO metadata and fast international fulfillment.',tags:['eco','popular']}
];
export const money=(value:number,currency='USD')=>new Intl.NumberFormat('en-US',{style:'currency',currency}).format(value);
