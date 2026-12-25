const app = getApp();
Page({
  data: {
    service: null,
    packages: [{ id: 1, name: '标准套餐', price: 0 }],
    selectedPackage: 0,
    staff: [{ name: '张阿姨', stars: 4.8, desc: '5年经验' }],
    showAgreement: false
  },
  onLoad(options) {
    const id = options.id;
    this.fetchServiceDetail(id);
  },
  fetchServiceDetail(id) {
    // 调用后端服务详情接口（若不存在则用本地模拟）
    wx.request({
      url: `${app.globalData.serverUrl}/api/service/${id}`,
      success: (res) => {
        if (res.data.id) {
          this.setData({ service: res.data, packages: res.data.packages });
        } else {
          this.useMockData(id);
        }
      },
      fail: () => this.useMockData(id)
    });
  },
  useMockData(id) {
    const mockMap = {
      1001: { name: '日常保洁3小时', price: 129, duration: '3小时', area: '80-100m²', content: '全屋表面除尘' },
      2001: { name: '深度保洁4小时', price: 229, duration: '4小时', area: '100-120m²', content: '高温蒸汽+死角' },
      3001: { name: '空调挂机清洗', price: 99, duration: '1小时', area: '不限', content: '高温蒸汽消毒' }
    };
    const service = mockMap[id] || mockMap[1001];
    const packages = [
      { id: 1, name: '标准套餐', price: service.price, desc: service.duration },
      { id: 2, name: '豪华套餐', price: service.price * 1.3, desc: '含增值服务' }
    ];
    this.setData({ service, packages });
  },
  selectPackage(e) {
    this.setData({ selectedPackage: e.currentTarget.dataset.index });
  },
  goBooking() {
    const pack = this.data.packages[this.data.selectedPackage];
    const service = this.data.service;
    wx.navigateTo({
      url: `/pages/booking/booking?service=${encodeURIComponent(JSON.stringify(service))}&package=${encodeURIComponent(JSON.stringify(pack))}`
    });
  },
  showTerms() { this.setData({ showAgreement: true }); },
  hideModal() { this.setData({ showAgreement: false }); }
});