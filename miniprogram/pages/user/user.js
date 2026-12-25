const app = getApp();
Page({
  data: {
    userInfo: { nickname: '', phone: '' },
    points: 0
  },
  onShow() {
    this.getUserInfo();
    this.getPoints();
  },
  getUserInfo() {
    const userId = app.globalData.userId;
    wx.request({
      url: `${app.globalData.serverUrl}/api/user?user_id=${userId}`,
      success: (res) => this.setData({ userInfo: res.data }),
      fail: () => {
        const local = wx.getStorageSync('userInfo');
        if (local) this.setData({ userInfo: local });
        else this.setData({ userInfo: { nickname: '用户', phone: '未绑定' } });
      }
    });
  },
  getPoints() {
    wx.request({
      url: `${app.globalData.serverUrl}/api/user/points?user_id=${app.globalData.userId}`,
      success: (res) => this.setData({ points: res.data.points }),
      fail: () => {
        const points = wx.getStorageSync('userPoints') || 0;
        this.setData({ points });
      }
    });
  },
  uploadLightTask() {
    wx.chooseImage({
      count: 1,
      success: (res) => {
        wx.uploadFile({
          url: `${app.globalData.serverUrl}/api/points/upload_light_task`,
          filePath: res.tempFilePaths[0],
          name: 'photo',
          formData: { task_type: 'cleaning' },
          success: (resp) => {
            const data = JSON.parse(resp.data);
            if (data.verified) {
              let newPoints = this.data.points + data.points_awarded;
              this.setData({ points: newPoints });
              wx.setStorageSync('userPoints', newPoints);
              wx.showToast({ title: `获得 ${data.points_awarded} 积分` });
            } else {
              wx.showToast({ title: '未识别到清洁行为', icon: 'none' });
            }
          }
        });
      }
    });
  },
  goOrders() { wx.switchTab({ url: '/pages/orders/orders' }); },
  goAddress() { wx.navigateTo({ url: '/pages/address_list/address_list' }); },
  goFavorites() { wx.navigateTo({ url: '/pages/favorites/favorites' }); },
  goCleaner() { wx.navigateTo({ url: '/pages/cleaner/cleaner' }); },
  goHouseHealth() { wx.navigateTo({ url: '/pages/house_health/house_health' }); },
  goSchedule() { wx.navigateTo({ url: '/pages/schedule/schedule' }); },
  goRoomRecog() { wx.navigateTo({ url: '/pages/room_recognition/room_recognition' }); },
  goHelp() { wx.navigateTo({ url: '/pages/help/help' }); },
  goAbout() { wx.navigateTo({ url: '/pages/about/about' }); }
});