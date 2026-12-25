Page({
  data: {
    categories: [
      { id: 1, name: '日常保洁', services: [{ id: 1001, name: '日常保洁3小时', price: 129 }, { id: 1002, name: '日常保洁4小时', price: 169 }] },
      { id: 2, name: '深度保洁', services: [{ id: 2001, name: '深度保洁4小时', price: 229 }, { id: 2002, name: '深度保洁6小时', price: 329 }] },
      { id: 3, name: '家电清洗', services: [{ id: 3001, name: '空调挂机清洗', price: 99 }, { id: 3002, name: '油烟机清洗', price: 149 }] },
      { id: 4, name: '月嫂育儿', services: [{ id: 4001, name: '月嫂26天', price: 12800 }] },
      { id: 5, name: '家电维修', services: [{ id: 5001, name: '冰箱不制冷维修', price: 199 }] },
      { id: 6, name: '搬家服务', services: [{ id: 6001, name: '小型搬家', price: 399 }] }
    ],
    currentIndex: 0,
    currentServices: []
  },
  onLoad() {
    this.setData({ currentServices: this.data.categories[0].services });
  },
  onTabClick(e) {
    const idx = e.currentTarget.dataset.index;
    this.setData({ currentIndex: idx, currentServices: this.data.categories[idx].services });
  },
  goDetail(e) {
    const id = e.currentTarget.dataset.id;
    wx.navigateTo({ url: `/pages/service_detail/service_detail?id=${id}` });
  }
});