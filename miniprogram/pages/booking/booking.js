const app = getApp();
Page({
  data: {
    service: null,
    package: null,
    date: '',
    timeSlot: '',
    timeOptions: ['09:00-11:00', '11:00-13:00', '13:00-15:00', '15:00-17:00', '17:00-19:00'],
    contactName: '',
    phone: '',
    remark: '',
    totalPrice: 0
  },
  onLoad(options) {
    if (options.service && options.package) {
      const service = JSON.parse(decodeURIComponent(options.service));
      const pack = JSON.parse(decodeURIComponent(options.package));
      this.setData({ service, package: pack, totalPrice: pack.price });
    }
    // 自动填充用户手机号（如果有）
    const user = wx.getStorageSync('userInfo');
    if (user && user.phone) this.setData({ phone: user.phone });
  },
  bindDate(e) { this.setData({ date: e.detail.value }); },
  bindTime(e) { this.setData({ timeSlot: this.data.timeOptions[e.detail.value] }); },
  bindName(e) { this.setData({ contactName: e.detail.value }); },
  bindPhone(e) { this.setData({ phone: e.detail.value }); },
  bindRemark(e) { this.setData({ remark: e.detail.value }); },
  submitOrder() {
    // 校验日期和时间段
    if (!this.data.date || !this.data.timeSlot) {
      wx.showToast({ title: '请选择日期和时间段', icon: 'none' });
      return;
    }
    // 构造订单对象
    const newOrder = {
      id: Date.now(),
      serviceName: this.data.service.name,
      price: this.data.totalPrice,
      date: this.data.date,
      timeSlot: this.data.timeSlot,
      contactName: this.data.contactName || '未填写',
      contactPhone: this.data.phone || '未填写',
      remark: this.data.remark,
      status: 'pending',
      statusText: '待付款'
    };
    // 读取现有订单，插入新订单
    let orders = wx.getStorageSync('orders') || [];
    orders.unshift(newOrder);
    wx.setStorageSync('orders', orders);
    wx.showToast({ title: '预约成功' });
    // 2秒后跳转到订单页
    setTimeout(() => {
      wx.switchTab({ url: '/pages/orders/orders' });
    }, 1500);
  }
});